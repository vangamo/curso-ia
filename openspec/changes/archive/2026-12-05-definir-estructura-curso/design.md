# Diseño: definir la estructura del curso

## Contexto

El repositorio solo contiene un `README.md` con el índice anterior, pensado para un máster, y la configuración de OpenSpec sin specs. La motivación está en `proposal.md`, en la sección "Por qué". Las restricciones de partida son:

- El curso es un producto propio: no hay límite de horas, créditos ni número de módulos.
- El formato final son ficheros Markdown cortos, publicados en una plataforma de cursos.
- El contenido debe ser lo más completo y actualizado posible, y la selección de lo esencial y de los itinerarios se hará al final.
- El perfil de entrada es amplio, desde personas sin programación hasta perfiles técnicos.

## Objetivos / Fuera de alcance

**Objetivos:**
- Fijar un contrato estable (estructura y estilo) que todos los changes de contenido posteriores puedan cumplir sin renegociarlo.
- Dejar el mapa de módulos de cada parte con detalle suficiente para empezar a desglosar lecciones.
- Preparar desde ya los metadatos que permitirán derivar itinerarios y planificar revisiones de actualidad.

**Fuera de alcance:**
- Redactar lecciones o decidir la lista de lecciones de cada módulo. Lo harán los changes de cada parte.
- Herramientas automáticas, como validar el *frontmatter* o generar itinerarios. Se valorarán cuando haya lecciones.
- La integración técnica con la plataforma de cursos.

## Decisiones

### 1. Una spec por parte más dos specs transversales
Las capacidades son `estructura-curso`, `estilo-editorial` y una spec por parte. Cada módulo es un requisito dentro de la spec de su parte, y los changes posteriores pueden modificar uno o varios módulos a la vez.

- *Alternativa descartada:* una spec por módulo. Serían 57 specs y los cambios de alcance entre módulos vecinos obligarían a tocar varias.
- *Alternativa descartada:* una spec "mapa" más una spec por parte. Duplicaría la lista de módulos en dos sitios.

### 2. Jerarquía parte–módulo–lección sin capítulos
Tres niveles bastan cuando los módulos son temáticos y pequeños. Si un módulo crece demasiado, se divide en dos. Así las rutas son cortas y se evita la ambigüedad entre "capítulo" y "módulo".

### 3. Orden de dificultad progresiva con valor desde el primer día
La Parte I, sin código, va antes que Python. Así el alumno obtiene valor inmediato y conoce de forma intuitiva los conceptos que construirá después, siguiendo la espiral usar → programar → orquestar → diseñar. Por ejemplo, el bucle del agente aparece como visión general de los bucles interno y externo en la Parte I, como bucle mínimo programado en la Parte II y con técnicas avanzadas en la Parte VI. Cada módulo define un gancho práctico, y en las partes menos "generativas" (II a IV) ese gancho conecta con la IA generativa para reducir el abandono.

- *Alternativa descartada:* un orden totalmente de arriba abajo (aplicaciones primero, fundamentos después). Ya hay gancho con la Parte I, y mantener los fundamentos antes de lo aplicado conserva la coherencia del Transformer como cierre de la Parte IV.

### 4. Metadatos de lección como base de itinerarios y revisiones
El *frontmatter* (ver la spec `estructura-curso`) hace que los itinerarios sean un filtro y no una reescritura. El campo `esencial` empieza como `pendiente` porque la decisión se toma al final. Los campos `volatilidad` y `revisado` permiten priorizar la actualización de lecciones, que es el principal riesgo de un curso de IA.

### 5. Concepto y herramienta en lecciones separadas
Las herramientas cambian cada pocos meses y los conceptos no. Separarlos limita el coste de mantenimiento a las lecciones marcadas como `volatil`.

### 6. Dos proyectos conductores con licencia limpia
- *El Bestiario*, en las Partes I a IV. Se basa en el SRD de rol (CC BY 4.0) y en mitologías de dominio público, y aporta datos tabulares, volumen y eventos para datos y ML.
- *El Detective*, en las Partes V a VII. Se basa en las obras de Sherlock Holmes, de dominio público, y aporta texto completo y razonamiento para RAG, grafos y agentes.

El cambio a mitad del curso funciona como gancho al pasar de fundamentos a aplicaciones.

- *Alternativa descartada:* El Señor de los Anillos o Harry Potter. Las obras están protegidas y las marcas muy vigiladas. Además, sería incoherente con el módulo de propiedad intelectual, que usa esta misma decisión como caso práctico.
- *Alternativa descartada:* un universo único inventado. Da control total, pero aporta poco volumen de datos realista para ML y Big Data.

### 7. Ubicación de contenidos, código y glosario
- Lecciones en `curso/`.
- Código de prácticas en `codigo/`, con rutas paralelas a las lecciones.
- Glosario único en `curso/glosario.md`.
- Proyecto final en `curso/08-proyecto-final/`.

El código separado mantiene las lecciones cortas y permite ejecutarlo y probarlo de forma independiente.

### 8. Hadoop como contexto y Spark como práctica
Hadoop explica de dónde vienen el data lake y Spark, pero hoy tiene poco uso práctico directo. Spark sí se practica, y siempre con el criterio de cuándo no hace falta.

### 9. El README pasa a ser la presentación del curso
El razonamiento de diseño vive en este change y, al archivarlo, en las specs. El `README.md` se reescribe orientado al alumno: qué es el curso, cómo se organiza y el mapa de partes.

## Riesgos / Compromisos

- [El contenido queda desactualizado rápidamente] → Separación entre concepto y herramienta, metadatos `volatilidad` y `revisado`, y revisión periódica priorizada.
- [El tono friki resta seriedad en las partes profesionales] → Recuadro obligatorio "En tu empresa, esto es..." en cada práctica y ejemplos del mundo real en cada lección.
- [Con 57 módulos el curso puede hacerse inabarcable] → Itinerarios derivados de los metadatos y decisión final de lecciones esenciales.
- [Las specs aproximadas de cada parte quedan desfasadas al desglosarlas] → Cada change de parte modifica su spec. Los requisitos son revisables por diseño.
- [Ambigüedad en los términos de las licencias del SRD o de imágenes] → Requisito de licencia limpia: ante la duda, el material no se incorpora.
- [La Parte I depende de productos comerciales que cambian] → Sus lecciones de herramienta se marcan como `volatil` y las conceptuales se mantienen independientes del proveedor.

## Plan de migración

1. Crear la estructura de carpetas `curso/` y `codigo/` con un `README.md` en cada parte y en cada módulo, sin lecciones.
2. Crear `curso/glosario.md` vacío, con su estructura.
3. Crear una plantilla de lección reutilizable que siga la spec `estilo-editorial`.
4. Reescribir el `README.md` raíz como presentación del curso.
5. Archivar el change para consolidar las nueve specs.

No hay contenido previo que migrar: el índice antiguo queda en el historial de git.

## Preguntas abiertas

- Versión del SRD de referencia (5.1 o 5.2). Ambas son CC BY 4.0; se decide al desarrollar la Parte III.
- Fuentes concretas de ilustraciones de dominio público para visión por computador y multimodal.
- Qué plataformas concretas de automatización sin código y de asistentes se usan como ejemplo en la Parte I. Se decide en su change, como lecciones `volatil`.
- Si conviene validar automáticamente el *frontmatter* cuando haya volumen de lecciones.
