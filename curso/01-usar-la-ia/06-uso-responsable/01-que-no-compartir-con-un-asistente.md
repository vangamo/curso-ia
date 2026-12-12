---
id: 01-06-01
titulo: 'Qué no compartir con un asistente'
parte: 01
modulo: 06
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-12]
volatilidad: estable
revisado: 2026-12
---

# Qué no compartir con un asistente

## Qué vas a aprender

- Qué ocurre con lo que escribes o subes a un servicio de IA.
- Qué cuatro tipos de información no conviene compartir, con un ejemplo de cada uno.
- Cómo hacer la tarea igualmente sin compartir lo que no debes.

## La idea clave

Todo lo que escribes o subes a un asistente sale de tu ordenador y queda en el servicio: se guarda, puede
usarse para entrenar modelos y una persona puede llegar a leerlo. Antes de compartir algo, pregúntate si
es un dato personal, un dato sensible, información confidencial o una credencial. Si lo es, quítalo,
cámbialo o usa un servicio que tu organización haya aprobado.

## Explicación

En [Memoria entre conversaciones](../02-chatbots-y-asistentes/05-memoria-entre-conversaciones.md) viste
una regla: antes de contar algo, piensa si te importaría que el *chatbot* lo recordara. Esta lección la amplía a todo lo que compartes, recuerde o no el asistente.

### Qué pasa con lo que compartes

Escribir en un *chatbot*, subirle un archivo, dejar que un agente lea tu correo o pasar datos por una
automatización tienen algo en común: la información viaja a los servidores de otra empresa. Allí pueden
pasarle tres cosas, según el servicio, el plan y tus ajustes:

- **Se guarda.** Las conversaciones se conservan en tu historial y, a menudo, un tiempo más después de que
  las borres.
- **Puede usarse para entrenar.** En muchos servicios, el uso de tus conversaciones para mejorar los
  modelos viene activado por defecto en los planes gratuitos y personales. Se puede desactivar, como verás
  en la lección siguiente.
- **Una persona puede leerla.** Algunos servicios explican en su ayuda que personas de la empresa revisan
  una parte de las conversaciones para mejorar la calidad o detectar abusos.

Lo mismo vale para un agente, que lee páginas y documentos en tu nombre, como viste en
[Autonomía y control](../04-agentes-desde-el-usuario/04-autonomia-y-control.md), y para una
automatización, que envía datos a la plataforma y al proveedor del modelo, como viste en
[Plataformas de flujos](../05-automatizacion-sin-codigo/03-plataformas-de-flujos.md).

### Cuatro tipos de información

1. **Datos personales, tuyos y de otros.** Un **[dato personal](../../glosario.md#d)** es cualquier
   información sobre una persona identificada o que se puede identificar: nombre, dirección, teléfono,
   correo, número de documento, una foto o la combinación de datos que permite saber quién es. Lo de otras
   personas pesa más: no te pertenece, y compartirlo puede exponerlas sin que lo sepan.
   *Ejemplo:* pegar la lista de asistentes de un curso, con sus teléfonos, para que el asistente la ordene.
2. **Datos sensibles.** La ley europea de protección de datos da una protección especial a ciertos datos
   personales, porque su difusión puede causar un daño grave: la salud, el origen étnico, las opiniones
   políticas, las creencias religiosas, la afiliación sindical, los datos genéticos y biométricos, y la
   vida y la orientación sexual. Añade, por sentido común, los datos de menores y los económicos, como una
   nómina o una cuenta bancaria.
   *Ejemplo:* subir el informe médico de un familiar para que el asistente lo explique.
3. **Información confidencial de tu empresa o de tus clientes.** Contratos, precios, planes, código
   propio, datos de clientes, documentos internos.
   *Ejemplo:* pegar un contrato con un cliente para que el asistente lo resuma.
4. **Credenciales y claves.** Contraseñas, códigos de verificación, claves de API, números de tarjeta.
   Ningún asistente las necesita para ayudarte.
   *Ejemplo:* pegar una clave de API en un *chatbot* para que te explique por qué no funciona una
   automatización.

En Europa, el Reglamento General de Protección de Datos se aplica también a los servicios de IA. Cómo se
aplica con detalle lo verás en el
[módulo de privacidad de la Parte III](../../03-datos/06-privacidad-legislacion-y-propiedad-intelectual/README.md).
Para usar un asistente basta con reconocer estos cuatro tipos.

### Cómo hacer la tarea sin compartirlo

Casi siempre puedes conseguir la misma ayuda sin entregar lo delicado:

- **Anonimiza.** Sustituye nombres, direcciones y números por marcadores: "Cliente A", "[dirección]",
  "[importe]". El asistente puede resumir un contrato igual de bien sin saber quién lo firma.
- **Resume o generaliza.** En lugar del informe médico, describe la duda: "¿qué significa que un análisis
  dé este valor alto en esta prueba?".
- **Inventa datos de ejemplo.** Para que te ayude con una hoja de cálculo, dale tres filas inventadas con
  el mismo formato que las reales.
- **Usa el servicio aprobado.** Muchas empresas contratan planes en los que los datos no se usan para
  entrenar y se guardan con condiciones revisadas. Si tu empresa tiene uno, usa ese y sigue su política.
  Si no tiene, no metas datos de la empresa en tu cuenta personal.

Y una regla para lo que ya has compartido: si pegas por error una contraseña o una clave, cámbiala. Borrar
la conversación no basta, porque puede seguir guardada un tiempo.

## Ejemplos

### En el proyecto conductor

Quieres organizar una partida de prueba de *El Bestiario* con seis amigos y pides al asistente que
reparta los personajes. Lo cómodo sería pegar la lista con sus nombres completos, sus correos y sus
teléfonos. El asistente no necesita nada de eso: le basta con "Jugador 1" a "Jugador 6" y lo que cada uno
prefiere jugar. Los datos de tus amigos se quedan en tu agenda.

### En el mundo real

Una enfermera quiere preparar una explicación sencilla de un tratamiento para sus pacientes. En lugar de
subir la historia clínica de un paciente, pide al asistente: "Explica en lenguaje sencillo en qué consiste
este tratamiento y qué cuidados hay que tener en casa". Obtiene lo que necesitaba sin que salga ningún
dato de salud de nadie.

### Contraejemplo o caso límite

Un empleado anonimiza un contrato cambiando los nombres de las empresas, pero deja la ciudad, el sector,
el importe exacto y la fecha de firma. Con esos datos, cualquiera del sector sabría de qué contrato se
trata. Anonimizar no es solo quitar nombres: es quitar todo lo que permite reconocer a la persona o a la
empresa.

## Pruébalo

Repasa tus últimas diez conversaciones con un asistente. Para cada una, marca si compartiste alguno de los
cuatro tipos de información. Si encuentras uno, piensa cómo podrías haber conseguido la misma respuesta
anonimizando, resumiendo o con datos inventados. Calcula unos 10 minutos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Comparte lo que necesitas para la tarea, sin datos que identifiquen a nadie.
- Usa datos reales de tu empresa solo en el servicio que tu empresa haya aprobado.

**Cuándo no:**

- No compartas datos de otras personas sin necesidad, aunque a ti no te importe.
- No compartas datos de salud, de menores ni credenciales en ningún asistente de uso personal.
- No des por anonimizado un texto al que solo le has quitado los nombres.

## Resumen

- Lo que compartes se guarda, puede usarse para entrenar y una persona puede leerlo.
- No compartas datos personales, datos sensibles, información confidencial ni credenciales.
- Casi siempre puedes anonimizar, resumir o inventar datos de ejemplo.
- Si pegas una credencial por error, cámbiala.

## Siguiente lección

[Los controles de privacidad en los chatbots de hoy](02-los-controles-de-privacidad-en-los-chatbots-de-hoy.md)
