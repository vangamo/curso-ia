---
id: 02-02-14
titulo: "Repaso: Matemáticas para IA"
parte: 02
modulo: 02
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-02-01, 02-02-02, 02-02-03, 02-02-04, 02-02-05, 02-02-06, 02-02-07, 02-02-08, 02-02-09, 02-02-10, 02-02-11, 02-02-12, 02-02-13]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Matemáticas para IA

## Qué vas a repasar

- [Las matemáticas que usa la IA](01-las-matematicas-que-usa-la-ia.md): datos como vectores, modelos
  como funciones, aprender como optimizar y salidas como probabilidades.
- [Vectores: una criatura en números](02-vectores-una-criatura-en-numeros.md): una lista ordenada de
  números, o una flecha con dirección y longitud.
- [Distancia y producto escalar](03-distancia-y-producto-escalar.md): cuánto distan dos vectores y
  cuánto coinciden en sus puntos fuertes.
- [Similitud del coseno](04-similitud-del-coseno.md): el ángulo entre dos vectores, sin importar su
  tamaño.
- [Matrices: muchas criaturas a la vez](05-matrices-muchas-criaturas-a-la-vez.md): multiplicar una
  matriz por un vector es hacer muchos productos escalares a la vez.
- [Escalar los datos antes de comparar](06-escalar-los-datos-antes-de-comparar.md): mín-máx y
  estandarización para que todas las columnas cuenten igual.
- [Derivadas: cuánto cambia una función](07-derivadas-cuanto-cambia-una-funcion.md): la pendiente,
  calculada con un paso pequeño.
- [El gradiente](08-el-gradiente.md): el vector de las derivadas parciales, que apunta cuesta arriba.
- [Descenso de gradiente: aprender bajando la pendiente](09-descenso-de-gradiente-aprender-bajando-la-pendiente.md):
  la función de pérdida, la regla de actualización y la tasa de aprendizaje.
- [Probabilidad: la incertidumbre en números](10-probabilidad-la-incertidumbre-en-numeros.md):
  distribuciones y probabilidad condicionada.
- [De puntuaciones a probabilidades: softmax](11-de-puntuaciones-a-probabilidades-softmax.md): de
  puntuaciones cualesquiera a una distribución, y elegir una muestra.
- [Describir datos: media, dispersión y correlación](12-describir-datos-media-dispersion-y-correlacion.md):
  resumir columnas y relacionarlas, sin confundir correlación con causa.
- [Qué criaturas se parecen](13-que-criaturas-se-parecen.md): vectores, escalado y coseno para
  encontrar parecidos.

## La idea clave

La IA representa los datos como vectores, los transforma multiplicando matrices de pesos, aprende esos
pesos bajando por el gradiente de una función de pérdida y expresa sus respuestas como probabilidades.
Entender esas operaciones, sin calcularlas a mano, te permite saber qué hace un sistema y cuándo
puede fallar.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. Un sistema de recomendación de libros convierte cada libro en un vector y ajusta los pesos de un
   modelo con las valoraciones de sus lectores. ¿Cuáles de las cuatro ideas del módulo aparecen?
2. Multiplicas el vector del trasgu, `[2, 8, 6, 3, 5]`, por 3. ¿Qué vector obtienes? ¿Qué le pasa a su
   dirección y a su longitud?
3. El kappa es `[6, 6, 5, 5, 4]` y el nue, `[5, 6, 5, 5, 7]`. Calcula su distancia euclídea y su
   producto escalar.
4. ¿Cuál es la similitud del coseno entre el trasgu y el trasgu multiplicado por 3? ¿Por qué los
   buscadores semánticos usan el coseno y no la distancia?
5. Multiplicas la matriz del canon, de 22 × 5, por una matriz de pesos traspuesta de 5 × 2. ¿Qué forma
   tiene el resultado? ¿Qué significa cada número?
6. Quieres comparar criaturas por sus atributos y por su número de apariciones en libros, que va de 1 a
   300. ¿Qué pasa si no escalas? ¿Qué harías?
7. La derivada de la pérdida en el peso 0,4 es 68. ¿Qué significa? ¿Hacia dónde moverías el peso?
8. En un punto, el gradiente de la pérdida con respecto a dos pesos es `[-61,7, -55,7]`. ¿Qué
   harías con cada peso, y con cuál más?
9. Entrenas un modelo y la pérdida, paso a paso, vale 126, 186, 276, 409... ¿Qué está pasando?
   - a) El modelo está aprendiendo, pero despacio: hay que dar más pasos.
   - b) La tasa de aprendizaje es demasiado grande: hay que reducirla.
   - c) La tasa de aprendizaje es demasiado pequeña: hay que aumentarla.
10. Las cuatro criaturas de las Islas Áureas son hostiles, y hay 10 criaturas hostiles en el canon.
    Calcula $P(\text{hostil} \mid \text{islas áureas})$ y $P(\text{islas áureas} \mid \text{hostil})$.
11. ¿Qué devuelve softmax para las puntuaciones `[1, 1]`? ¿Y para `[11, 11]`? ¿Por qué un LLM no elige
    siempre la palabra más probable?
12. La fuerza media del canon es 6,64 y la mediana, 8. ¿Por qué son tan distintas? Si en tu ciudad las
    ventas de paraguas y los atascos están muy correlacionados, ¿los paraguas causan atascos?
13. En la práctica, el cuélebre y el draugr salen como la pareja más parecida. ¿Es un error del
    programa? ¿Cuándo no usarías este método para encontrar criaturas parecidas?

**Reto final.** Amplía el programa de la práctica con los rasgos de la tradición: añade una columna por
rasgo que aparezca en el canon, con un 1 si la criatura lo tiene y un 0 si no. Esta forma de convertir
una lista de categorías en números se llama **codificación *one-hot***. Vuelve a calcular los vecinos.
¿En cuántos casos comparte ahora la más parecida el tipo, la región o el comportamiento? Después busca
la pareja **menos** parecida del canon, la de coseno más bajo, con los cinco atributos estandarizados,
y explica por qué lo es mirando sus fichas.

## Resumen

- Un vector representa un dato; su dirección es el perfil y su longitud, el tamaño.
- La distancia, el producto escalar y el coseno miden parecidos distintos; el coseno ignora el tamaño.
- Una matriz por un vector son muchos productos escalares: así funcionan las capas de una red.
- Aprender es bajar por el gradiente de la pérdida con una tasa de aprendizaje bien elegida.
- Los modelos dan probabilidades, con softmax, y los datos se describen con media, dispersión y
  correlación.

## Siguiente lección

[Módulo 3. Entorno de desarrollo](../03-entorno-de-desarrollo/README.md)

## Soluciones

**1.** Las cuatro. Cada libro es un **vector**; el modelo que predice la valoración es una **función**
con pesos; ajustar los pesos con las valoraciones es **optimizar**; y si el sistema elige al azar entre
los mejores libros para variar las recomendaciones, usa **probabilidades**. Lección 01.

**2.** `[6, 24, 18, 9, 15]`. La dirección no cambia, porque el perfil es el mismo, y la longitud se
multiplica por 3. Lección 02.

**3.** La resta es `[1, 0, 0, 0, -3]`, así que la distancia es $\sqrt{1 + 9} = \sqrt{10} \approx 3{,}16$.
El producto escalar es $30 + 36 + 25 + 25 + 28 = 144$. Lección 03.

**4.** 1, porque las dos flechas apuntan en la misma dirección. Los buscadores usan el coseno porque
comparan perfiles, el tema de un texto, y un documento largo y uno corto sobre lo mismo no tienen por
qué tener vectores de la misma longitud. Lección 04.

**5.** 22 × 2: una fila por criatura y una columna por cada fila de pesos. Cada número es la suma
ponderada de los atributos de una criatura con uno de los dos juegos de pesos, como el ataque y la
defensa de la lección. Lección 05.

**6.** Las apariciones, con valores de hasta 300, decidirían solas la distancia, y los atributos, de 1
a 10, apenas contarían. Estandarizaría todas las columnas, o usaría mín-máx si los datos no tienen
valores extremos. Lección 06.

**7.** Que, en 0,4, la pérdida sube al aumentar el peso, a un ritmo de 68 por unidad. Para reducirla,
bajaría el peso: ya se ha pasado del fondo del valle, que está en 0,3637. Lección 07.

**8.** Las dos derivadas parciales son negativas, así que subiría los dos pesos, en la dirección
contraria al gradiente, `[61,7, 55,7]`. El primero algo más, porque su derivada es mayor en valor
absoluto: reduce más la pérdida. Lección 08.

**9.** La b. La pérdida crece en cada paso: el peso salta de un lado al otro del valle, cada vez más
lejos, y el aprendizaje diverge. La a no es, porque con un aprendizaje lento la pérdida bajaría poco a
poco, no subiría. La c tampoco: una tasa pequeña hace pasos cortos, nunca dispara la pérdida.
Lección 09.

**10.** $P(\text{hostil} \mid \text{islas áureas}) = 4/4 = 1$: todas las criaturas de las Islas Áureas
son hostiles. $P(\text{islas áureas} \mid \text{hostil}) = 4/10 = 0{,}4$: de las hostiles, cuatro de cada
diez son de las Islas Áureas. Son preguntas distintas. Lección 10.

**11.** `[0,5, 0,5]` en los dos casos: solo importan las diferencias entre puntuaciones, y sumar 10 a
las dos no cambia nada. Un LLM elige una muestra de la distribución para que sus respuestas varíen y no
sean siempre la misma frase; la temperatura regula cuánto. Lección 11.

**12.** Hay unas pocas criaturas muy débiles, con fuerza 1 o 2, que bajan la media; la mediana solo mira
el valor central y no se ve afectada. Los paraguas no causan atascos: los dos aumentan por una tercera
causa, la lluvia. Correlación no es causalidad. Lección 12.

**13.** No es un error: los dos tienen casi los mismos atributos de juego, y el programa mide eso. No
usaría este método si lo que busco es un parecido de tradición, origen o historia, porque esos datos no
están en el vector. Lección 13.

**Reto final.** No hay una única solución. Comprueba que cada columna nueva solo contiene ceros y unos,
que la matriz tiene una columna por rasgo distinto del canon y que las pruebas siguen pasando. La
pareja menos parecida con los cinco atributos estandarizados es la del
[púca](../../../proyectos/el-bestiario/criaturas/puca.md) y los
[troles](../../../proyectos/el-bestiario/criaturas/troles.md), con un coseno de -0,98: el púca es ágil,
astuto y mágico, y los troles, fuertes, resistentes y torpes. Son perfiles opuestos.
