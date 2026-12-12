# Diseño: desarrollar el Módulo 5 de la Parte I, "Automatización sin código"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- Los Módulos 1 a 4 están redactados. Sus changes siguen abiertos con tareas del autor (esquemas de
  pantalla y formularios de los lectores), anotadas en `manual-tasks.md`. Este change no depende de
  ellas, pero sí de las reglas que ya están en la guía de estilo: servicios de pago, esquemas de
  pantalla, prácticas sin código y, desde el Módulo 4, la alternativa gratuita en una lección opcional.
- El borrador de "Para el siguiente change" del piloto del Módulo 4 estima entre 8 y 10 lecciones,
  con pares de concepto y herramienta. Pide comprobar pronto qué plataformas tienen plan gratuito,
  porque la práctica debe dejar una automatización funcionando. También pide explicar la diferencia
  entre un agente y una automatización enlazando la lección 01-04-01, y enlazar el "punto de control
  humano" del glosario sin redefinirlo.
- Las lecciones 01-02-19, 01-02-20 y 01-04-14 ya prometen este módulo: los disparadores por sucesos,
  los varios pasos entre aplicaciones y la diferencia con las tareas programadas y las tareas largas.
- La Parte VI, Módulo 12, cubre "la automatización de procesos de negocio con IA, disparadores, colas
  y puntos de control humano" con código. Este módulo es su versión de usuario, sin código.
- El canon de *El Bestiario* tiene una sección "Qué no entra en el canon" y unos pasos para ampliarlo
  que piden comprobar cada propuesta. Es una tarea repetitiva con reglas escritas, y sirve de ejemplo
  conductor.
- **Comprobación previa de planes gratuitos** (búsqueda web del 12 de diciembre de 2026; se confirma
  en la ayuda oficial al redactar):
  - Zapier, de Estados Unidos, limita su plan gratuito a flujos de dos pasos y 100 tareas al mes. Un
    disparador, un paso con LLM y una acción ya son tres pasos.
  - Make, de la República Checa, tiene un plan gratuito con 1.000 créditos al mes y dos escenarios
    activos. Su IA se paga con esos créditos, y la tarifa de los modelos cambió el 10 de diciembre
    de 2026.
  - n8n, de Alemania, solo tiene una prueba en la nube. Su versión gratuita hay que instalarla.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 10 lecciones del módulo, con los criterios para reconocer una tarea automatizable como
  eje.
- Fijar una práctica que se pueda hacer gratis y deje una automatización funcionando.
- Medir el módulo con el piloto ligero, sin frenar la redacción.

**Fuera de alcance:**
- Automatizar con código, las API como tema y la seguridad de las credenciales (Partes II y VI).
- La privacidad a fondo (Módulo 6).
- Una automatización de referencia exportada al repositorio.

## Decisiones

### 1. Diez lecciones en cuatro bloques

| Lección | Tipo | Contenido |
| --- | --- | --- |
| **Qué es una automatización** | | |
| 01 Qué tareas se pueden automatizar | `teoria` | Es el objetivo del módulo. Criterios: se repite, empieza con un suceso reconocible, sus pasos se pueden escribir, trabaja con datos digitales y tolera un error que alguien revisa. Qué aporta la IA: los pasos que antes necesitaban leer y decidir. Automatización (pasos fijos), tarea programada (a una hora, un encargo) y agente (decide sus pasos), enlazando 01-02-19 y 01-04-01 |
| 02 Disparadores, pasos y acciones | `teoria` | La anatomía de un flujo: qué lo pone en marcha, qué hace con los datos y qué deja hecho fuera. Los datos que pasan de un paso a otro. Las condiciones y las rutas. Diagrama en Mermaid |
| **Las plataformas de flujos** | | |
| 03 Plataformas de flujos | `teoria` | Qué hace una plataforma: conectores, cuentas conectadas, ejecuciones, historial. Cómo se cobra (tareas, operaciones, créditos o ejecuciones) y por qué un mismo flujo cuesta distinto en cada una. Qué datos salen de tus cuentas, con enlace al Módulo 6 |
| 04 Las plataformas de flujos de hoy | `herramienta` | Plataformas de varios proveedores, con su plan gratuito y sus límites. Las funciones de automatización de los propios *chatbots* como alternativa para casos sencillos |
| **La IA dentro del flujo** | | |
| 05 Un paso con LLM | `teoria` | Qué hace bien un paso con LLM dentro de un flujo: clasificar, extraer datos, resumir, redactar un borrador. El *prompt* del paso, con las piezas del Módulo 3 y una salida con formato fijo (01-03-05). Por qué la misma entrada puede dar salidas distintas y qué implica eso para un flujo |
| 06 El paso con LLM en las plataformas de hoy | `herramienta` | Cómo se añade el paso en las plataformas de la lección 04: IA incluida en la plataforma o conectada con la cuenta de un proveedor de modelos. Coste en el plan gratuito. Los pasos de agente que ofrecen algunas plataformas, con enlace a la Parte VI, Módulo 12 |
| 07 Cuando el flujo falla | `teoria` | Los fallos habituales: el disparador no salta, una aplicación conectada falla, el LLM responde fuera del formato o se equivoca, se agota el límite del plan. El historial de ejecuciones. Avisos, reintentos, rutas alternativas y pasar el caso a una persona. Diagrama en Mermaid |
| 08 El punto de control humano en un flujo | `teoria` | Dónde ponerlo: antes de lo que afecta a otras personas o no se puede deshacer. Cómo se ve: un correo o mensaje de aprobación, una hoja de revisión, un borrador en lugar de un envío. Cuándo se puede quitar: tras revisar muchas ejecuciones sin errores, y nunca en acciones irreversibles. Enlaza 01-04-04 y el término del glosario |
| **Cierre** | | |
| 09 Crea tu automatización | `practica` | Ver la decisión 3 |
| 10 Repaso | `practica` | Con `editorial/plantilla-repaso.md` |

- *Alternativa descartada:* una lección "Elegir la plataforma", como la 21 del Módulo 2. El criterio
  de elección va en la 03 y en la tabla de la 04. Con ella el módulo pasaría a 11 lecciones, por
  encima del máximo estimado.
- *Alternativa descartada:* juntar errores y punto de control en una lección. Son dos ideas, cada una
  con su diagrama, y la lección quedaría por encima del máximo de palabras.

### 2. Pares de concepto y herramienta en las lecciones 03 a 06

Se aplica la decisión 1 del diseño del Módulo 2, como en el Módulo 4:

- **Concepto (impar):** qué es, cómo funciona visto desde fuera, cuándo usarlo y cuándo no, y sus
  riesgos. No nombra productos.
- **Herramienta (par):** al menos dos plataformas de proveedores distintos y, cuando exista, una
  europea. Lleva:
  - una tabla comparativa con producto, país, dónde se usa, plan gratuito y sus límites, y cómo se
    cobra;
  - un esquema de pantalla como máximo;
  - un "Pruébalo" corto;
  - enlaces a la ayuda oficial.

  Su único prerrequisito obligatorio es la lección de concepto.

**Plataformas candidatas**, que se comprueban al redactar en la ayuda oficial y quedan con la fecha en
`revisado`:

| Par | Candidatos |
| --- | --- |
| 03 y 04, plataformas | Make (República Checa), Zapier y Microsoft Power Automate (Estados Unidos), n8n (Alemania), y las automatizaciones de los *chatbots* (las tareas con disparador de ChatGPT, ya citadas en 01-02-20) como alternativa para casos sencillos |
| 05 y 06, paso con LLM | La IA incluida en esas plataformas y la conexión con un proveedor de modelos. Si la práctica la necesita, una opción con nivel gratuito, confirmando si se puede usar desde la Unión Europea |

Las plataformas que hay que instalar, como la versión gratuita de n8n, se nombran pero no se usan en
el "Pruébalo" ni en la práctica, porque instalar un servidor queda fuera de un módulo sin código.

### 3. Práctica al final: tu propia automatización

La práctica va al final, porque necesita los criterios, la plataforma, el paso con LLM, los errores y
el punto de control. Sus `prerrequisitos` son las lecciones 01, 04, 06, 07 y 08. Tiene cinco pasos:

1. **Elige la tarea.** Con los criterios de la lección 01, el alumno escribe la tarea en una frase:
   "Cuando pase X, quiero que se haga Y". Si no tiene una tarea propia a mano, construye el flujo de
   propuestas de criatura (ver abajo).
2. **Dibuja el flujo.** En papel o en un documento: disparador, pasos, acción, dónde va el paso con
   LLM, dónde va el punto de control y qué datos salen hacia qué servicio.
3. **Constrúyelo.** En la plataforma elegida al redactar. El *prompt* del paso con LLM sale de la
   biblioteca del alumno (01-03-08), con una salida de formato fijo, y el flujo comprueba esa salida.
4. **Pruébalo con tres casos.** Uno normal, uno límite y uno que debe fallar. En el historial de
   ejecuciones, comprueba qué ha pasado en cada uno y corrige.
5. **Actívalo y revísalo.** Lo deja activo y, al cabo de unos días, revisa las ejecuciones reales y
   anota una mejora. Este paso cierra el escenario "Gancho práctico": la automatización queda
   funcionando.

Lleva el recuadro "En tu empresa, esto es...", con ejemplos de clasificar solicitudes, extraer datos
de facturas o preparar respuestas que revisa una persona. Para la opción de *El Bestiario* lleva
además el aviso "Si trabajas con tu propio mundo...".

**El flujo de propuestas de criatura** es el ejemplo conductor de las lecciones y la opción por
defecto de la práctica:

- **Disparador:** una respuesta nueva en un formulario "Propón una criatura", con nombre, tradición,
  fuente y una descripción breve.
- **Paso con LLM:** recibe la propuesta, la lista de regiones del canon y las reglas de "Qué no entra
  en el canon", y devuelve tres campos: `region` (una de las siete o `ninguna`), `decision`
  (`aceptable`, `revisar` o `rechazar`) y `motivo` (una frase).
- **Comprobación:** si `decision` no es uno de los tres valores, el flujo va a la ruta de error y
  avisa.
- **Acción y punto de control:** añade una fila a una hoja de cálculo y envía un correo al alumno con
  la propuesta y la decisión. Ninguna criatura entra en el canon sin que la apruebe una persona.

La práctica no añade nada al repositorio: el canon solo cambia a mano, según los pasos de su
`README.md`.

**Plataforma de la práctica.** Se elige al redactar la lección 06 y se anota en `piloto.md`. Debe
permitir en su plan gratuito un disparador, un paso con LLM y al menos una acción, sin instalar nada.
Hoy, Make parece cumplirlo; Zapier no, por su límite de dos pasos. Si ninguna lo cumple, se aplica la
regla de servicios de pago: aviso al principio y la alternativa gratuita más cercana. Si es corta, va
dentro de la práctica; si tiene pasos propios, en una lección opcional, como en el Módulo 4.

**Claves de API.** Si el paso con LLM necesita la clave de un proveedor de modelos:

- la práctica explica cómo obtenerla y pegarla en la plataforma, que la guarda;
- da tres reglas: no compartirla, no pegarla en un *chatbot* y borrarla si se expone;
- enlaza la Parte VI, Módulo 13, para la gestión de credenciales.

Se añade entonces esa regla a la guía de estilo, para los módulos que vengan.

### 4. Ejemplos de las lecciones

Cada lección usa el flujo de propuestas de criatura en "En el proyecto conductor" para la parte que le
toca:

- la 01 comprueba que la tarea cumple los criterios;
- la 02 lo dibuja;
- la 05 escribe el *prompt*;
- la 07 lo hace fallar con una propuesta ambigua;
- la 08 pone la aprobación.

Así la práctica no explica nada nuevo, solo lo reúne. Los ejemplos "En el mundo real" son de vida
personal y de trabajo: facturas, solicitudes de clientes, citas, lecturas.

### 5. Diagramas y esquemas

- **Diagramas en Mermaid**, que escribe Claude sin trabajo del autor: la anatomía de un flujo (02), la
  ruta de error (07) y la rama de aprobación (08).
- **Esquemas de pantalla**, uno como máximo en las lecciones 04 y 06, con las reglas de la guía de
  estilo. Mejor el editor de flujos de la plataforma de la práctica, para que el alumno lo reconozca
  después. Claude prepara la ficha de cada esquema en `piloto.md` y el autor lo dibuja.

### 6. Piloto ligero

Lo eligió el autor en el Módulo 3 y se repite como en el Módulo 4:

- **Ficha por lección** en `piloto.md`, con la plantilla del Módulo 4, que incluye las filas "Datos de
  producto comprobados" y "Tiempo del esquema de pantalla".
- **Sin revisión temprana.** Se redacta el módulo completo. Los formularios de los Lectores A y E se
  copian en `piloto.md` cuando lleguen.
- **Revisión final** con las reglas de decisión del Módulo 4, más una nueva: "Ningún lector consigue
  dejar la automatización activa con el plan gratuito → Revisar la plataforma de la práctica y la
  lección 06".
- **Tareas del autor** en `manual-tasks.md`, con el identificador `01-05-LL`:
  - una por lección y lector, para entregar y recoger formularios;
  - una por lección, para la revisión del autor;
  - una por esquema de pantalla;
  - hacer la práctica y anotar el tiempo.

### 7. Términos del glosario previstos

Automatización, disparador, acción, flujo, conector y ejecución, entre otros. "Punto de control
humano" ya existe: la lección 08 lo enlaza en su primera aparición del módulo. La definición actual
ya cita las automatizaciones, así que no se cambia.

### 8. Sin código

Como los Módulos 2 a 4, el módulo no tiene programas. La práctica se construye en un editor visual. La
sección "Código" del `README.md` del módulo dice que no tiene código y deja de enlazar la carpeta
vacía de `codigo/`.

## Riesgos / Compromisos

- [Planes gratuitos que cambian o se recortan] → Las lecciones 04 y 06 son `volatil` y llevan la fecha
  en `revisado`. La práctica no depende de una plataforma en sus pasos: nombra la elegida como
  ejemplo y describe lo que se hace en términos de la lección 02.
- [Coste del paso con LLM en créditos] → La práctica pide probar con tres casos y dejar el flujo con
  un disparador de poco volumen. La lección 03 explica cómo se cobra antes de construir nada.
- [Datos personales en un flujo] → El escenario "Datos que pasan por el flujo" pide empezar con datos
  de prueba, y el ejemplo conductor solo usa propuestas de criatura.
- [Acciones irreversibles automatizadas] → El escenario "Punto de control humano en un flujo" pide la
  aprobación antes de enviar, publicar o borrar, y la práctica la incluye.
- [Adelantar la Parte VI] → Los pasos de agente se nombran en la 06 y se enlazan; las credenciales se
  tratan solo como "pegar y no compartir".
- [Clave de API desde la Unión Europea] → Si la práctica la necesita, se confirma en la ayuda oficial
  que el nivel gratuito del proveedor se puede usar desde la Unión Europea, y se anota en la ficha.

## Plan de migración

1. Crear `piloto.md` y la sección del Módulo 5 en `manual-tasks.md`; cambiar la sección "Código" del
   `README.md` del módulo.
2. Redactar las lecciones 01 a 10, con las fichas de los esquemas, el `README.md` del módulo y los
   términos del glosario. Elegir la plataforma de la práctica al redactar la 06.
3. Enlazar el flujo de propuestas desde el `README.md` del canon.
4. Revisión final cuando lleguen los formularios y "Para el siguiente change".
5. Archivar el change, después de los changes de los Módulos 2 a 4 si siguen abiertos.
