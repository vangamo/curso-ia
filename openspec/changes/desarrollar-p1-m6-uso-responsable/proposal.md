# Propuesta: desarrollar el Módulo 6 de la Parte I, "Uso responsable"

## Por qué

Los Módulos 1 a 5 remiten al Módulo 6 en una docena de sitios, con promesas concretas:
- qué información no compartir con un asistente (01-01-00, 01-02-02, 01-02-05, 01-02-09, 01-02-21 y
  01-04-04);
- cómo verificar respuestas de forma sistemática (01-01-07);
- la pérdida de práctica al delegar (01-01-11);
- los sesgos visibles (01-01-12);
- la propiedad intelectual de las imágenes "al estilo de" (01-02-15);
- la transparencia sobre el propio uso de la IA (01-01-12);
- los datos que salen de un flujo (01-05-03 y 01-05-09).

Es el último módulo de la Parte I y la primera pasada del hilo de ética del curso. Con él, la parte
queda completa y el autor puede pasar a las Partes II y III. Se repite el piloto ligero de los Módulos
3 a 5.

## Qué cambia

- El módulo "Uso responsable" pasa a tener **9 lecciones en un orden fijo**, del 01 al 09, agrupadas
  en cuatro bloques que siguen el objetivo del módulo:
  - lo que compartes (01 y 02);
  - lo que recibes (03 a 05);
  - lo que publicas (06 y 07);
  - cierre (08 y 09).
- **Concepto y herramienta solo en la privacidad.** Qué no compartir es una lección de concepto
  (`teoria`, `estable`). Los controles de privacidad de los *chatbots* van en una lección de
  herramienta (`herramienta`, `volatil`), que no repite la memoria ni las conversaciones temporales
  del Módulo 2. El resto del módulo son lecciones de concepto.
- **Lo que recibes.** Tres lecciones:
  - un método para verificar respuestas, que amplía las alucinaciones del Módulo 1 sin repetirlas;
  - una técnica para reconocer sesgos visibles;
  - la pérdida de práctica y la confianza excesiva al delegar.
- **Lo que publicas.** Dos lecciones:
  - nociones básicas de propiedad intelectual sobre el contenido generado, sin asesoría legal y
    enlazando la Parte III;
  - cuándo y cómo decir que has usado IA.
- **La práctica**, al final del módulo, deja al alumno una lista de comprobación personal de uso
  responsable, con tres apartados: antes de compartir, antes de usar una respuesta y antes de
  publicar. La aplica a un caso real: la guía del mundo de *El Bestiario* del Módulo 4 antes de
  publicarla, o un trabajo propio.
- **Enlaces de los módulos anteriores.** Las lecciones de los Módulos 1 a 5 que hoy enlazan el
  `README.md` del Módulo 6 pasan a enlazar la lección concreta que cumple cada promesa.
- **Piloto ligero**, como en los Módulos 3 a 5:
  - fichas por lección;
  - formularios de los Lectores A y E cuando lleguen;
  - revisión final.

  Las tareas del autor, incluido el esquema de pantalla de la lección de herramienta, se anotan en
  `manual-tasks.md`.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-1-usar-la-ia`: el requisito "Módulo Uso responsable" pasa a nivel de lección. Fija la lista
  ordenada, el par de concepto y herramienta de la privacidad, el método de verificación, la lista de
  comprobación de la práctica y el límite con la Parte III (Privacidad, legislación y propiedad
  intelectual) y la Parte VII (Ética aplicada y cumplimiento).

## Impacto

- `curso/01-usar-la-ia/06-uso-responsable/`: las 9 lecciones, la ficha de su esquema de pantalla para
  el autor y el `README.md` del módulo. El `README.md` lleva la lista de lecciones, los términos clave
  y una sección "Código" que dice que el módulo no tiene código.
- Las lecciones de los Módulos 1, 2, 4 y 5 que enlazan el Módulo 6: solo cambia el destino del
  enlace, no su texto.
- `curso/glosario.md`: los términos nuevos del módulo. "Sesgo", "Alucinación", "Marca de agua",
  "*Deepfake*" y "Conversación temporal" ya existen y se enlazan.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del
  autor de este módulo.

**Fuera de alcance:**

- El RGPD aplicado a la IA, la detección y anonimización de datos personales y las licencias de datos y
  modelos (Parte III, Módulo 6).
- La auditoría de sesgos, las métricas de equidad, la evaluación de conformidad con el Reglamento
  Europeo de IA y las políticas internas de uso (Parte VII, Módulo 5).
- La seguridad de los sistemas de IA, como la inyección de *prompt*, que ya se explicó desde el usuario
  en 01-04-04 (Parte VI, Módulo 13).
- Asesoría legal: las lecciones dan nociones generales y dicen cuándo consultar a un profesional o a
  la política de la empresa.
- Cambiar los enlaces al `README.md` del Módulo 5 por enlaces a sus lecciones, que queda para la
  revisión final de la Parte I.
- Las tareas pendientes de los changes de los Módulos 2 a 5, que siguen en esos changes y en
  `manual-tasks.md`.
