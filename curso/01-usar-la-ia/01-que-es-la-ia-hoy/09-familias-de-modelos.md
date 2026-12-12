---
id: 01-01-09
titulo: "Familias de modelos"
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-04]
volatilidad: estable
revisado: 2026-12
---

# Familias de modelos

## Qué vas a aprender

- Qué diferencia a unos modelos de otros, más allá de la marca.
- Qué son los modelos abiertos y cerrados, grandes y pequeños, de razonamiento y multimodales.
- Con qué criterios elegir una familia de modelos para una tarea.

## La idea clave

Los modelos cambian cada pocos meses, pero las familias en las que se agrupan son estables. Si sabes
si un modelo es abierto o cerrado, grande o pequeño, de razonamiento o no y qué tipos de contenido
admite, sabrás qué esperar de él antes de probarlo.

## Explicación

En la primera práctica viste que chatbots distintos daban respuestas distintas a la misma pregunta.
Parte de la diferencia es el azar con el que cada modelo elige las palabras. Pero la mayor parte
viene de que son **modelos distintos**: entrenados con datos diferentes, de tamaños diferentes y
ajustados con objetivos diferentes.

Cada empresa ofrece varios modelos a la vez, y un mismo chatbot puede usar uno u otro según el plan
o la tarea. En lugar de memorizar nombres que caducan, aprende a clasificarlos en cuatro ejes. Los
nombres concretos de hoy están en la lección siguiente, [Quién es quién hoy](10-quien-es-quien-hoy.md).

### Abiertos y cerrados

Un modelo es, en esencia, un fichero enorme con millones o miles de millones de números: los
**[parámetros](../../glosario.md#p)** que el modelo ajustó durante el entrenamiento.

- **[Modelos cerrados](../../glosario.md#m).** La empresa no publica los parámetros. Solo puedes usar el modelo a través de
  sus servicios: su chatbot o su servicio para programadores. Suelen ser los más potentes del
  momento.
- **[Modelos abiertos](../../glosario.md#m)** (*open weights*). La empresa publica los parámetros, y cualquiera puede
  descargarlos y ejecutar el modelo en sus propios ordenadores, sin enviar datos a nadie. Algunos
  permiten además su uso comercial y su modificación, según su licencia.

Un matiz: "abierto" no suele significar que se publique todo. Lo habitual es publicar los
parámetros, pero no los datos de entrenamiento ni todos los detalles de cómo se entrenó.

### Grandes y pequeños

El tamaño de un modelo se mide por su número de parámetros. A grandes rasgos:

- **Modelos grandes:** más conocimientos y mejor razonamiento, pero más lentos, más caros y
  necesitan centros de datos para funcionar.
- **Modelos pequeños:** más rápidos y baratos, y algunos caben en un portátil o incluso en un móvil.
  Rinden menos en tareas complejas, pero de sobra en muchas tareas sencillas, como clasificar o
  resumir textos cortos.

Muchas empresas publican el mismo modelo en varios tamaños, para que elijas el equilibrio entre
calidad, velocidad y coste.

### De razonamiento

Los **[modelos de razonamiento](../../glosario.md#m)** se entrenan para "pensar antes de responder": antes de dar la
respuesta, escriben un razonamiento intermedio paso a paso, que a veces puedes ver y a veces no.
Rinden mejor en problemas de matemáticas, lógica, programación o planificación, en los que conviene
ir por partes. A cambio, tardan más y consumen más *tokens*, los trozos de texto con los que trabaja el modelo,
así que son más caros. Para una
pregunta sencilla no aportan nada.

Muchos chatbots te dejan elegir entre un modo rápido y un modo de razonamiento, o lo deciden ellos
según la pregunta.

### Multimodales

Un modelo **[multimodal](../../glosario.md#m)** trabaja con más de un tipo de contenido. Hay que mirar dos cosas por
separado:

- **Qué entiende:** texto, imágenes, documentos, audio o vídeo. Por ejemplo, describir una foto o
  leer un PDF escaneado.
- **Qué genera:** texto, imágenes, audio o vídeo.

Muchos modelos actuales entienden texto e imágenes pero solo escriben texto. Cuando un chatbot te
genera una imagen, a menudo lo hace con otro modelo especializado al que llama por detrás.

## Ejemplos

### En el proyecto conductor

| Tarea sobre *El Bestiario* | Familia adecuada |
| --- | --- |
| Generar mil fichas de criaturas con el mismo formato | Un modelo pequeño: es una tarea repetitiva y el coste se multiplica por mil |
| Diseñar un sistema de combate equilibrado entre criaturas | Un modelo de razonamiento: hay muchas reglas que deben encajar |
| Describir la ilustración de una criatura | Un modelo multimodal que entienda imágenes |
| Trabajar con el bestiario sin conexión a internet | Un modelo abierto y pequeño, ejecutado en tu ordenador |

### En el mundo real

Un hospital quiere resumir informes clínicos, pero no puede enviar datos de pacientes a servidores
de terceros. Elige un modelo abierto de tamaño medio y lo ejecuta en sus propios servidores. Pierde
algo de calidad frente al mejor modelo cerrado, pero cumple con la protección de datos.

### Contraejemplo

Elegir siempre el modelo más grande y con razonamiento parece lo más seguro, pero para clasificar
correos en "urgente" o "no urgente" es como contratar a un catedrático para ordenar el correo:
funciona, pero tarda más y cuesta mucho más que un modelo pequeño que lo haría igual de bien.

## Cuándo sí / cuándo no

**Cuándo sí:**

- **Modelo cerrado grande:** cuando necesitas la máxima calidad y no te importa usar un servicio
  externo.
- **Modelo abierto:** cuando los datos no pueden salir de tu organización, necesitas controlar la
  versión que usas o quieres evitar depender de un proveedor.
- **Modelo pequeño:** para tareas sencillas y repetitivas, o cuando importan la velocidad y el coste.
- **Modelo de razonamiento:** para problemas de varios pasos, como cálculos, lógica, código o
  planificación.

**Cuándo no:**

- No uses un modelo de razonamiento para preguntas sencillas: solo añade espera y coste.
- No elijas un modelo abierto solo porque sea gratis: ejecutarlo necesita equipos y mantenimiento,
  que también cuestan.
- No des por hecho que un modelo entiende imágenes o audio: compruébalo antes de diseñar una tarea
  que lo necesite.

En la [Parte V](../../05-ia-generativa/README.md) aprenderás a comparar y seleccionar modelos con
datos, y a ejecutar modelos abiertos y pequeños en tu propio equipo.

## Resumen

- Los modelos se agrupan en familias estables, aunque los nombres concretos cambien cada pocos meses.
- Abiertos o cerrados: si la empresa publica los parámetros o solo ofrece el modelo como servicio.
- Grandes o pequeños: más calidad frente a más velocidad y menos coste.
- De razonamiento: piensan paso a paso antes de responder; mejores en problemas complejos, más lentos
  y caros.
- Multimodales: entienden o generan más de un tipo de contenido.

## Siguiente lección

[Quién es quién hoy](10-quien-es-quien-hoy.md)
