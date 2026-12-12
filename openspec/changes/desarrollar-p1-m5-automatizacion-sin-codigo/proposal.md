# Propuesta: desarrollar el Módulo 5 de la Parte I, "Automatización sin código"

## Por qué

Las tareas programadas del Módulo 2 (01-02-19 y 01-02-20) y las tareas largas del Módulo 4 (01-04-14)
remiten al Módulo 5 para las automatizaciones con disparadores y varios pasos entre aplicaciones. Es
el último módulo práctico de la Parte I, y su objetivo, que el alumno identifique tareas repetitivas
que la IA puede automatizar, completa el resultado de la parte: "ha creado una automatización sin
escribir código". El autor quiere avanzar rápido hacia las Partes II y III, así que se repite el
piloto ligero de los Módulos 3 y 4.

## Qué cambia

- El módulo "Automatización sin código" pasa a tener **10 lecciones en un orden fijo**, del 01 al 10,
  agrupadas en cuatro bloques:
  - qué es una automatización (01 y 02);
  - las plataformas de flujos (03 y 04);
  - la IA dentro del flujo (05 a 08);
  - cierre (09 y 10).
- **Qué automatizar.** La primera lección da los criterios para reconocer una tarea automatizable
  con IA, que es el objetivo del módulo. También explica en qué se diferencia una automatización, con
  pasos fijos, de una tarea programada y de un agente, que decide sus pasos. Enlaza los Módulos 2 y 4
  en lugar de repetirlos.
- **Concepto y herramienta.** Las plataformas de flujos y el paso con LLM se presentan en pares, como
  en los Módulos 2 y 4:
  - una lección de concepto (`teoria`, `estable`);
  - otra de herramienta (`herramienta`, `volatil`), con plataformas de varios proveedores y al menos
    una europea.
- **Errores y control.** Una lección trata el manejo de errores básico: avisos, reintentos, historial
  de ejecuciones y respuestas del LLM que no tienen el formato esperado. Otra trata el punto de
  control humano dentro de un flujo. Este término ya está en el glosario desde el Módulo 4: se
  enlaza, no se redefine.
- **Ejemplo conductor.** Un flujo que recibe propuestas de criatura para *El Bestiario* desde un
  formulario y aplica las reglas de "Qué no entra en el canon" con un paso de LLM. Después guarda el
  resultado y espera la aprobación del autor antes de dar nada por bueno.
- **La práctica**, al final del módulo, deja funcionando una automatización con un paso de LLM
  aplicada a una tarea del propio alumno, de su vida o de su trabajo. Si el alumno no tiene una tarea
  propia a mano, puede construir el flujo de propuestas de criatura. Se hace en una plataforma con
  plan gratuito que admita un disparador, un paso de LLM y al menos una acción.
- **Piloto ligero**, como en los Módulos 3 y 4:
  - fichas por lección;
  - formularios de los Lectores A y E cuando lleguen;
  - revisión final.

  Las tareas del autor, incluidos los esquemas de pantalla, se anotan en `manual-tasks.md`.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-1-usar-la-ia`: el requisito "Módulo Automatización sin código" pasa a nivel de lección, con
  la lista ordenada, los pares de concepto y herramienta, la práctica con plan gratuito y el límite
  con la Parte VI.

## Impacto

- `curso/01-usar-la-ia/05-automatizacion-sin-codigo/`: las 10 lecciones, las fichas de sus esquemas
  de pantalla para el autor y el `README.md` del módulo. El `README.md` lleva la lista de lecciones,
  los términos clave y una sección "Código" que dice que el módulo no tiene código.
- `curso/glosario.md`: los términos nuevos del módulo. "Punto de control humano" ya existe y se
  enlaza.
- `proyectos/el-bestiario/README.md`: una frase que anuncia el flujo de propuestas de criatura del
  Módulo 5, en el párrafo que ya cita los Módulos 3 y 4.
- `editorial/guia-de-estilo.md`, solo si la práctica necesita una clave de API. En ese caso se añade
  una regla sobre cómo pedirla y guardarla sin programar.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del
  autor de este módulo.

**Fuera de alcance:**

- El Módulo 6 de la Parte I, en su propio change. Este módulo solo avisa de qué datos pasan por un
  flujo y enlaza el Módulo 6.
- Automatizar con código, construir agentes y los patrones de automatización inteligente con colas y
  equipos de agentes, que se ven en la Parte VI, Módulos 10 y 12. La gestión segura de credenciales
  es de la Parte VI, Módulo 13.
- Las API y las peticiones HTTP como tema, que son de la Parte II. Si la práctica necesita una clave
  de API, se explica solo cómo obtenerla y guardarla en la plataforma.
- Las tareas pendientes de los changes de los Módulos 2, 3 y 4, que siguen en esos changes y en
  `manual-tasks.md`.
