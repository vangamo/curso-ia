---
id: 02-05-03
titulo: "Memoria y VRAM"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-02]
volatilidad: estable
revisado: 2026-12
---

# Memoria y VRAM

## Qué vas a aprender

- Qué ocupa memoria cuando ejecutas un modelo: los pesos, las activaciones y la caché de claves y
  valores.
- Por qué la velocidad de la memoria marca cuántos *tokens* por segundo genera un modelo.
- Qué es la memoria unificada y por qué permite ejecutar modelos grandes fuera de una GPU dedicada.

## La idea clave

Para ejecutar un modelo, sus pesos tienen que estar en la memoria del procesador que calcula: en la
**VRAM** si es una GPU dedicada, en la RAM si es la CPU. Si no caben, el modelo no funciona o funciona muy
despacio. Y aunque quepan, la velocidad de esa memoria pone un techo a la velocidad del modelo, porque
cada *token* obliga a leer todos los pesos. Por eso, al elegir hardware para IA, la primera pregunta no es
cuánto calcula, sino **cuánta memoria tiene y a qué velocidad**.

## Explicación

### RAM y VRAM

Tu equipo tiene una memoria principal, la RAM, que comparten la CPU y los programas. Una GPU dedicada
tiene además su propia memoria, la **[VRAM](../../glosario.md#v)** (*video RAM*), montada junto a ella y
mucho más rápida que la RAM. La GPU solo calcula a toda velocidad con lo que está en su VRAM.

Una GPU de consumo tiene del orden de 8 a 32 GB de VRAM, y una de centro de datos, del orden de cien GB
o más. Un portátil normal tiene del orden de 8 a 32 GB de RAM. Las cifras de productos concretos están
en [El hardware de IA hoy](07-el-hardware-de-ia-hoy.md).

### Qué ocupa memoria

Cuando ejecutas un modelo, la memoria se reparte en tres partes:

1. **Los pesos.** Todos los parámetros del modelo. Ocupan el número de parámetros por los bytes de cada
   uno: un modelo de 7.000 millones de parámetros, con 2 bytes por parámetro, son 14 GB. Es, con mucho,
   la parte mayor, y no cambia mientras el modelo funciona. Cómo reducir los bytes por parámetro lo verás
   en [Precisión numérica](04-precision-numerica.md).
2. **Las activaciones.** Los resultados intermedios de cada capa mientras se calcula un *token*. Para
   usar un modelo son pequeñas, porque se descartan en cuanto la capa siguiente las usa. Al entrenarlo,
   en cambio, crecen mucho, como verás en [Entrenar frente a inferir](05-entrenar-frente-a-inferir.md).
3. **La caché de claves y valores.** Para generar cada *token*, el modelo consulta todos los anteriores.
   Para no recalcularlos una y otra vez, guarda de cada *token* ya procesado dos vectores por capa: la
   clave y el valor. Es la **[caché de claves y valores](../../glosario.md#c)** (*KV cache*).

### La caché crece con el contexto

La caché de claves y valores crece con cada *token* de la conversación. Por cada *token* guarda:

```text
2 (clave y valor) × capas × cabezas × tamaño de cada cabeza × bytes por número
```

Las capas, las cabezas y su tamaño son datos de la arquitectura de cada modelo, que publican sus autores.
En un modelo clásico de 7.000 millones de parámetros como Mistral 7B, son unos 128 KB por *token*. Con un
contexto de 4.096 *tokens*, la caché ocupa 0,5 GB; con 32.768 *tokens*, más de 4 GB. Y si el modelo
atiende a varios usuarios a la vez, cada conversación tiene su propia caché.

Por eso un modelo que cabe con una conversación corta puede quedarse sin memoria con un documento largo.
La [ventana de contexto](../../glosario.md#v) máxima de un modelo, que viste en
[La ventana de contexto](../../01-usar-la-ia/01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md), es lo que **puede** leer; cuánto
contexto usas de verdad lo decides tú, y decide cuánta memoria hace falta. Algunos modelos recientes
reducen esta caché combinando capas de atención, que la necesitan, con otros tipos de capas que no.

### El ancho de banda marca los *tokens* por segundo

Generar un *token* obliga a leer todos los pesos de la memoria. La velocidad a la que la memoria entrega
datos es su **[ancho de banda](../../glosario.md#a)**, en GB por segundo. De ahí sale una cuenta sencilla:

```text
tokens por segundo, como mucho = ancho de banda de la memoria / tamaño de los pesos
```

Con una memoria de 100 GB/s y un modelo de 4 GB, el modelo no puede pasar de unos 25 *tokens* por
segundo, por mucho que calcule el procesador. En la práctica se queda por debajo, porque hay más
trabajo que leer los pesos.

Las memorias de una GPU de consumo entregan del orden de cientos de GB por segundo a casi 2 TB por
segundo; la RAM de un portátil, del orden de decenas de GB por segundo. Esa diferencia, más que la
potencia de cálculo, explica por qué un modelo responde mucho más deprisa en una GPU.

### Cuando el modelo no cabe

Si los pesos no caben en la VRAM, programas como Ollama reparten el modelo: una parte en la GPU y el
resto en la RAM, que calcula la CPU. Funciona, pero la parte de la CPU marca el ritmo, y el modelo va
mucho más lento. Si tampoco cabe en la RAM, no arranca.

### La memoria unificada

En los ordenadores de Apple con chips propios, y en algunos equipos recientes de otros fabricantes, la
CPU y la GPU comparten una sola memoria grande y rápida: la **[memoria unificada](../../glosario.md#m)**.
No hay VRAM separada: la GPU puede usar casi toda la memoria del equipo. Un ordenador con 64 GB de memoria
unificada puede cargar modelos que no caben en ninguna GPU de consumo. Su ancho de banda es menor que el
de las mejores GPU, así que genera menos *tokens* por segundo, pero puede ejecutar modelos mucho
mayores.

## Ejemplos

### En el proyecto conductor

El modelo que ejecutaste en el Módulo 4 tiene 1.700 millones de parámetros, guardados con algo más de
4 bits cada uno: sus pesos ocupan algo más de 1 GB. Con el modelo cargado y un contexto de 4.096
*tokens*, Ollama informaba de 1,2 GB en memoria, todo en la CPU. Generaba unos 9 *tokens* por segundo: el
procesador leía del orden de 10 GB de pesos por segundo, lo que da de sí la RAM de un portátil.

### En el mundo real

Una consultora quiere ejecutar en su oficina un modelo de 32.000 millones de parámetros para analizar
contratos largos. Los pesos, comprimidos a 4 bits, ocupan unos 16 GB, y con contratos de 30.000 *tokens*
la caché suma varios GB más. Una GPU de consumo de 16 GB se queda corta; un equipo con 64 GB de memoria
unificada lo carga entero, aunque genere el texto más despacio.

### Contraejemplo o caso límite

La memoria total del equipo engaña. El portátil de pruebas tiene 17 GB de RAM, pero, con el navegador y
el editor abiertos, solo le quedaban libres unos 2 GB. Un modelo que en teoría cabe puede no cargar, o
dejar el equipo sin memoria para el resto de programas. Cuenta con la memoria que puedes dedicar al
modelo, no con la que pone en la caja.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Calcula la memoria antes de descargar un modelo grande: pesos, más la caché para el contexto que vas
  a usar, más un margen.
- Mira el ancho de banda, además de la cantidad, si te importa la velocidad de respuesta.

**Cuándo no:**

- No compares equipos solo por su potencia de cálculo para usar modelos de lenguaje: la memoria suele
  pesar más.
- No subas el contexto al máximo del modelo si no lo necesitas: la caché crece con él.

## Resumen

- Un modelo necesita sus pesos en la memoria del procesador que calcula: la VRAM de la GPU o la RAM.
- Los pesos ocupan parámetros por bytes por parámetro; la caché de claves y valores crece con el
  contexto y con el número de conversaciones.
- Los *tokens* por segundo tienen un techo: el ancho de banda de la memoria entre el tamaño de los pesos.
- Si el modelo no cabe en la VRAM, una parte va a la CPU y todo va más lento.
- La memoria unificada comparte una memoria grande entre CPU y GPU, y permite modelos mayores a menor
  velocidad.

## Siguiente lección

[Precisión numérica](04-precision-numerica.md)
