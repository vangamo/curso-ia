---
id: 01-02-21
titulo: 'Elegir el asistente y la función'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-02-01, 01-02-03, 01-02-05, 01-02-07, 01-02-09, 01-02-11, 01-02-13, 01-02-15, 01-02-17, 01-02-19]
volatilidad: estable
revisado: 2026-12
---

# Elegir el asistente y la función

## Qué vas a aprender

- Un criterio para decidir, ante una tarea, qué función del *chatbot* usar.
- Qué debe tener el asistente que elijas para esa tarea.
- Cómo combinar funciones en lugar de elegir solo una.

## La idea clave

Antes de elegir *chatbot*, elige la función: pregúntate qué necesita la tarea (información de fuera,
tus documentos, un resultado que editar, continuidad o trabajar sin ti). Después elige el asistente
que tenga esas funciones en tu plan, con unas condiciones de privacidad que te sirvan.

## Explicación

### Por qué elegir la función primero

Los *chatbots* cambian cada pocos meses: uno añade una función, otro la retira, un tercero la cambia
de plan. Si eliges primero el producto, tendrás que volver a decidir cada vez que cambie. Las
funciones, en cambio, son estables: lo que viste en las lecciones de concepto de este módulo seguirá
valiendo aunque cambien los nombres. Por eso el criterio empieza por la tarea.

### Paso 1: qué necesita la tarea

Hazte estas preguntas, en este orden. Cada respuesta afirmativa señala una función:

| Pregunta                                                          | Si la respuesta es sí                                                        |
| ----------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| ¿Necesita información reciente o que no conoces?                  | [Búsqueda web](07-busqueda-web.md)                                           |
| ¿Necesita comparar muchas fuentes y puedo esperar unos minutos?   | [Investigación profunda](11-investigacion-profunda.md)                       |
| ¿Trabaja sobre mis documentos o mis datos?                        | [Análisis de archivos](09-analisis-de-archivos.md)                           |
| ¿Voy a volver sobre el tema en varias conversaciones?             | [Proyectos](01-proyectos-organizar-el-trabajo-por-temas.md)                  |
| ¿Repito siempre las mismas indicaciones?                          | [Instrucciones personalizadas](03-instrucciones-personalizadas.md)           |
| ¿Me ayuda que recuerde mi situación entre conversaciones?         | [Memoria](05-memoria-entre-conversaciones.md), o una conversación temporal si no |
| ¿El resultado es un documento, código o algo que voy a pulir?     | [Espacios de edición](13-espacios-de-edicion.md)                             |
| ¿El resultado es una imagen?                                      | [Generación de imágenes](15-generacion-de-imagenes.md)                       |
| ¿Me resulta más fácil hablar o enseñar que escribir?              | [Voz e imagen](17-voz-e-imagen-conversar-mas-alla-del-texto.md)              |
| ¿Tiene que hacerse solo, a una hora, sin que lo pida?             | [Tareas programadas](19-tareas-programadas.md)                               |

Si ninguna pregunta sale que sí, basta con una conversación normal. Y si salen varias, no elijas: la
mayoría de las tareas reales combinan funciones.

### Paso 2: qué debe tener el asistente

Con la lista de funciones, filtra los asistentes con estas cuatro preguntas:

1. **¿Tiene esas funciones en mi plan?** Algunas funciones solo están en planes de pago o tienen
   límites bajos en el gratuito. Mira las tablas de las lecciones de herramienta, o la ayuda oficial
   si han pasado meses.
2. **¿Puedo usarlo con estos datos?** Si la tarea usa información personal o de tu empresa, lo que
   manda es lo que permita tu organización y la política de privacidad del servicio: dónde guarda
   los datos, si los usa para entrenar y qué controles te da. Lo verás a fondo en el
   [Módulo 6](../06-uso-responsable/02-los-controles-de-privacidad-en-los-chatbots-de-hoy.md).
3. **¿Encaja con lo que ya uso?** Si tu trabajo está en un procesador de textos, un correo o un
   almacenamiento concreto, un asistente que exporta o se conecta con ellos te ahorra pasos.
4. **¿Me da buenos resultados en esta tarea?** Ningún *chatbot* es el mejor en todo. Si dudas entre
   dos, haz la misma tarea en los dos, como en la práctica del Módulo 1, y quédate con el que
   responde mejor.

### El flujo completo

```mermaid
flowchart TD
    A[Una tarea] --> B{¿Qué necesita?}
    B -->|Información de fuera| C[Búsqueda web o investigación profunda]
    B -->|Mis documentos o datos| D[Análisis de archivos]
    B -->|Continuidad| E[Proyecto, instrucciones y memoria]
    B -->|Un resultado que pulir| F[Espacio de edición o imágenes]
    B -->|Que se haga solo| G[Tarea programada]
    C & D & E & F & G --> H{¿Qué asistente?}
    H --> I[Tiene las funciones en mi plan]
    I --> J[Puedo usarlo con estos datos]
    J --> K[Encaja con lo que ya uso]
    K --> L[Da buenos resultados en esta tarea]
```

No hace falta seguirlo de forma rígida. Con la práctica, harás estas preguntas en segundos.

### Combinar funciones

Las funciones se suman. Un ejemplo típico: un **proyecto** con tus documentos e **instrucciones**,
donde abres conversaciones que **buscan en la web** cuando hace falta y escriben el resultado en un
**espacio de edición**. Es, de hecho, lo que vas a construir en la práctica siguiente.

## Ejemplos

### En el proyecto conductor

Quieres preparar una aventura en _El Bestiario_. Las preguntas dan: vas a volver sobre ella en varias
sesiones (proyecto), tiene que respetar el canon (documento e instrucciones), quieres pulir el texto
(espacio de edición) y una ilustración para la portada (imágenes). Ninguna necesita información de
fuera. Eliges un asistente con proyectos y espacio de edición en tu plan; si no genera imágenes,
haces la portada en otro.

### En el mundo real

Una abogada tiene que preparar un informe sobre un cambio legislativo para un cliente. Necesita
información reciente y comparar fuentes (investigación profunda), trabajar sobre el contrato del
cliente (análisis de archivos) y redactar el informe (espacio de edición). Como el contrato es
confidencial, el segundo filtro decide: solo puede usar el asistente que su despacho tiene contratado
con garantías de privacidad, aunque otro tenga mejores informes.

### Contraejemplo o caso límite

Alguien elige el *chatbot* "que más funciones tiene" y paga el plan más caro, pero solo lo usa para
reescribir correos. Ninguna pregunta del primer paso salía que sí: una conversación normal en un plan
gratuito habría bastado.

## Pruébalo

Calcula unos 10 minutos, sobre papel.

1. Elige tres tareas reales de tu trabajo o de tu vida.
2. Para cada una, recorre las preguntas del paso 1 y anota qué funciones necesita.
3. Pasa el filtro del paso 2 con los *chatbots* que conoces y decide cuál usarías. Si dudas entre dos,
   anota la tarea para probarla en los dos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Antes de empezar una tarea nueva que vas a repetir o que te va a llevar tiempo.
- Cuando vas a elegir un plan de pago o recomendar un asistente a tu equipo.
- Cuando un producto cambia o retira una función que usabas.

**Cuándo no:**

- Para una pregunta rápida: usa el *chatbot* que tengas abierto.
- Para decidir por los demás sin conocer sus datos ni lo que permite su organización.

## Resumen

- Elige primero la función, a partir de lo que necesita la tarea, y después el asistente.
- Las funciones son estables; los productos y sus planes, no.
- Filtra los asistentes por plan, por privacidad, por encaje con lo que usas y por resultados.
- La mayoría de las tareas combinan varias funciones.

## Siguiente lección

[Configura tu asistente](22-configura-tu-asistente.md)
