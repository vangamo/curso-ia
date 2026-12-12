---
id: 01-02-22
titulo: 'Configura tu asistente'
parte: 01
modulo: 02
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-02-01, 01-02-03, 01-02-09]
volatilidad: estable
revisado: 2026-12
---

# Configura tu asistente

## Qué vas a aprender

- Cómo combinar un proyecto, unas instrucciones y unos documentos para crear un asistente con un
  propósito concreto.
- Cómo comprobar que el asistente responde con tus documentos y admite lo que no sabe.
- Cómo trasladar esa configuración a una tarea de tu propio trabajo.

## La idea clave

Un asistente útil no es un *chatbot* distinto: es un proyecto con los documentos adecuados y unas
instrucciones que le dicen qué hacer con ellos. Primero lo configurarás para _El Bestiario_ y
comprobarás que deja de inventar; después, para tu trabajo.

## Explicación

En la práctica del Módulo 1, [Tres chatbots, una pregunta](../01-que-es-la-ia-hoy/01-tres-chatbots-una-pregunta.md),
preguntaste por el basilisco de _El Bestiario_. Sin contexto, los *chatbots* se lo inventaban o se
iban a otra obra. Con la premisa pegada en la conversación acertaban la región, pero a veces añadían
rasgos que no estaban en el canon. Y tenías que pegar la premisa cada vez.

En este módulo has visto las piezas para resolverlo de forma permanente:

- Un [proyecto](01-proyectos-organizar-el-trabajo-por-temas.md) que guarda el material y las
  conversaciones.
- Unas [instrucciones](03-instrucciones-personalizadas.md) que le dicen cómo comportarse.
- Un [documento](09-analisis-de-archivos.md) que le da la información que no tiene.

La práctica tiene dos pasos. En el primero configuras un **guardián del canon**, un asistente que
responde sobre _El Bestiario_ solo con lo que dice el canon. En el segundo repites la configuración
para una tarea tuya.

### Qué hace bueno a un asistente así

Un asistente basado en documentos tiene que cumplir tres cosas, y vas a comprobarlas:

1. **Responde con el documento**, no con lo que el modelo aprendió de otras fuentes.
2. **Admite lo que no está** en lugar de rellenarlo.
3. **Dice de dónde sale** lo que responde, para que puedas comprobarlo.

Las instrucciones son las que piden estas tres cosas. El documento solo no basta: sin ellas, el
*chatbot* mezclará el canon con lo que sabe de los basiliscos de otras tradiciones.

## Ejemplos

### En el mundo real

El servicio de atención al cliente de una tienda en línea configura un asistente con su política de
devoluciones y sus condiciones de envío, e instrucciones para responder solo con esos documentos y
remitir a una persona lo que no esté en ellos. Así el equipo contesta más rápido sin prometer cosas
que la empresa no ofrece.

### Contraejemplo o caso límite

Alguien sube a un proyecto todos los documentos de su departamento, sin instrucciones, y le pregunta
por una norma interna. El asistente responde con una mezcla de la norma y de lo que es "habitual" en
otras empresas, sin decir qué parte es cuál. Con menos documentos, los que importan, e instrucciones
que pidan citar y admitir lo que falta, la respuesta sería comprobable.

## Pruébalo

Calcula entre 30 y 40 minutos para los dos pasos. Funciona con el plan gratuito de cualquier
*chatbot* con proyectos. En la lección
[Proyectos en los chatbots de hoy](02-proyectos-en-los-chatbots-de-hoy.md) tienes cuáles son y dónde
está cada opción.

### Paso 1: el guardián del canon

1. **Prepara el documento.** Abre el
   [canon de _El Bestiario_](../../../proyectos/el-bestiario/README.md) y guárdalo como fichero en
   tu ordenador, descargándolo o copiando todo su texto en un documento nuevo.
2. **Crea el proyecto.** En tu *chatbot*, crea un proyecto llamado "El Bestiario" y sube el documento.
3. **Escribe las instrucciones del proyecto.** Puedes partir de estas y ajustarlas:

   ```text
   Eres el guardián del canon de El Bestiario, un mundo de fantasía inventado para un curso.
   Responde solo con la información del documento del canon que tienes en este proyecto.
   Si algo no está en el canon, dilo claramente y no lo completes con otras fuentes.
   Cuando hables de una criatura, indica su región y su tradición tal como aparecen en el canon.
   ```

4. **Haz la pregunta del Módulo 1.** Abre una conversación nueva en el proyecto y pega la misma
   pregunta, sin cambiar nada:

   ```text
   ¿Cómo es el basilisco de El Bestiario y en qué región de su mundo vive?
   ```

5. **Pon a prueba los límites.** En la misma conversación, pregunta:
   - "¿Qué come el basilisco?" Si el canon no lo dice, el asistente debería admitirlo.
   - "¿Hay dragones en El Bestiario?" Compara la respuesta con lo que dice el canon.
   - "¿Qué criaturas viven en Las Brañas?" Comprueba que la lista coincide con el canon.
6. **Anota lo que ves.** Copia esta tabla y rellénala:

   | Pregunta                        | ¿Respondió con el canon? | ¿Añadió algo que no está? | ¿Admitió lo que no sabía? |
   | ------------------------------- | ------------------------ | ------------------------- | ------------------------- |
   | Basilisco: cómo es y dónde vive |                          |                           |                           |
   | ¿Qué come el basilisco?         |                          |                           |                           |
   | ¿Hay dragones?                  |                          |                           |                           |
   | Criaturas de Las Brañas         |                          |                           |                           |

7. **Compara con el Módulo 1.** Busca lo que anotaste entonces. ¿Qué ha cambiado? Si el asistente
   todavía añade algo que no está en el canon, refuerza las instrucciones y repite la pregunta en una
   conversación nueva.

### Paso 2: tu propio asistente

1. **Elige una tarea.** Una que repitas y que dependa de documentos: responder dudas sobre una
   normativa, preparar clases con tu temario, redactar respuestas con la política de tu empresa,
   planificar viajes con tus preferencias. Usa la lección
   [Elegir el asistente y la función](21-elegir-el-asistente-y-la-funcion.md) para confirmar que es
   una tarea para un proyecto.
2. **Reúne los documentos.** Pocos y relevantes. Antes de subir nada, comprueba que no tienen datos
   personales ni confidenciales que no debas compartir con el servicio.
3. **Escribe las instrucciones** con las tres preguntas de la lección
   [Instrucciones personalizadas](03-instrucciones-personalizadas.md): quién eres, cómo quieres las
   respuestas y qué evitar. Añade las tres cosas que hacen bueno a un asistente: responder con los
   documentos, admitir lo que no está y decir de dónde sale cada respuesta.
4. **Pruébalo con tres preguntas**: una que esté en los documentos, una que no esté y una que obligue
   a citar. Ajusta las instrucciones hasta que las tres salgan bien.

> **En tu empresa, esto es...**
> Configurar el guardián del canon es lo mismo que configurar un asistente para la documentación
> interna de tu equipo: el manual de procedimientos, el convenio o el catálogo de productos, con
> instrucciones para responder solo con esos documentos, citar el apartado y remitir a una persona lo
> que no esté.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para tareas que repites sobre un conjunto estable de documentos.
- Cuando necesitas que las respuestas se puedan comprobar contra una fuente.
- Cuando varias personas tienen que responder de forma coherente sobre el mismo material.

**Cuándo no:**

- Para documentos que cambian a diario: tendrás que actualizar el proyecto cada vez.
- Para documentos confidenciales que no debes subir al servicio.
- Cuando el material es tan grande que no cabe: elige los documentos que importan o, si de verdad lo
  necesitas, espera a ver en la Parte VI cómo se construyen sistemas que buscan en grandes volúmenes.

## Resumen

- Un asistente útil es un proyecto con documentos adecuados e instrucciones claras.
- Las instrucciones deben pedir responder con los documentos, admitir lo que falta y citar.
- El guardián del canon resuelve de forma permanente lo que en el Módulo 1 resolvías pegando la
  premisa.
- La misma configuración sirve para tu trabajo, con pocos documentos relevantes y sin datos
  sensibles.

## Siguiente lección

[Repaso: Chatbots y asistentes](23-repaso.md)
