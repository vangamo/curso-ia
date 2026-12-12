# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso; el resto las prepara Claude y las revisa el autor.

## 1. Canon de *El Bestiario*

- [x] 1.1 Proponer dos o tres nombres para el mundo de *El Bestiario*, comprobar que no coinciden con obras ni marcas conocidas y obtener la aprobación del autor; verificar que el nombre aprobado queda anotado en `piloto.md` o en el propio `README.md` del proyecto
- [x] 1.2 Crear `proyectos/el-bestiario/README.md` con la premisa corta (pensada para pegarla en un chatbot), la descripción ampliada con regiones inspiradas cada una en una tradición mitológica o folclórica, y la sección para ampliar el canon o crear un mundo propio con IA que remite a los Módulos 3 y 4; verificar que cumple los escenarios del requisito "Proyectos conductores" (canon mínimo, ampliación, sin seres sagrados de religiones vivas) y "Licencia limpia de los materiales" (fuentes antiguas o abiertas, sin criaturas de franquicias)
- [x] 1.3 Presentar la carpeta `proyectos/` en el `README.md` raíz y en `codigo/README.md`, explicando su relación con `curso/` y `codigo/` según el requisito "Materiales de los proyectos conductores"; verificar que los enlaces a `proyectos/el-bestiario/` funcionan

## 2. Retirada del SRD y recursos editoriales

- [x] 2.1 Reescribir la sección de licencias y atribución y la descripción de *El Bestiario* del `README.md` raíz sin el SRD, basándola en mitologías de dominio público y fuentes abiertas; verificar que el fichero no contiene "SRD" ni "Wizards"
- [x] 2.2 Actualizar la descripción del proyecto conductor en los `README.md` de las Partes I a IV; verificar con una búsqueda que ninguno menciona el SRD
- [x] 2.3 En `editorial/guia-de-estilo.md`, retirar la sección del SRD, actualizar la descripción de *El Bestiario* y añadir las reglas nuevas de licencia (versiones modernas de los mitos, criaturas de franquicias, seres de religiones vivas), la regla de compatibilidad de las prácticas con el canon y el formato del aviso "**Si trabajas con tu propio mundo...**" para prácticas ligadas al canon; verificar que cubre cada escenario de la delta de `estilo-editorial`
- [x] 2.4 Añadir a la guía de estilo las convenciones de imágenes (carpeta `img/`, texto alternativo, Mermaid para estructura y flujo, `.excalidraw.svg` para ilustraciones conceptuales, cuándo basta Markdown, colores y exportación de la decisión 7, indicando que el reparto es provisional), la regla de `.md` frente a `.mdx` y la regla de prerrequisitos conceptuales; verificar que cubre los requisitos "Imágenes y diagramas", "Nomenclatura de carpetas y ficheros" e "Identificador estable de lección" de la delta de `estructura-curso`
- [x] 2.5 Actualizar el comentario del campo `prerrequisitos` de `editorial/plantilla-leccion.md` con el criterio conceptual; verificar que el comentario distingue entre lección necesaria y lección que solo precede
- [x] 2.6 Buscar "SRD" en `README.md`, `curso/`, `editorial/` y `proyectos/`, y verificar que no queda ninguna mención

## 3. Preparación del piloto

- [x] 3.1 Crear `piloto.md` en la carpeta del change con la plantilla de ficha de medición (métricas de la decisión 2), la tabla de reglas de decisión (decisión 3), el formulario común de lectores (decisión 4, con lectores anónimos "Lector A, B, C..." y su perfil) y la sección vacía "Para el siguiente change"; verificar que contiene todas las métricas, reglas y campos del formulario del diseño
- [x] 3.2 **(autor)** Reunir a los lectores y registrarlos en `piloto.md` como "Lector A, B, C..." con su perfil, sin nombres; verificar que hay al menos un lector no técnico además del autor. El autor decidió en la revisión temprana cerrar el piloto con dos lectores (uno no técnico y uno técnico júnior), porque no encuentra más; si aparecen más lectores, sus comentarios se incorporan más adelante, fuera del piloto

## 4. Lecciones de la revisión temprana

- [x] 4.1 Redactar `01-tres-chatbots-una-pregunta.md` (`practica`): la misma pregunta sobre *El Bestiario* a varios chatbots en dos rondas, sin contexto y con la premisa enlazada desde `proyectos/el-bestiario/`, con los tres tipos de respuesta previstos (admite que no sabe, se va a otra obra, inventa) y la lección que explica cada uno; añadir sus términos a `curso/glosario.md` y rellenar su ficha en `piloto.md`; verificar el escenario "Gancho práctico", el *frontmatter* completo y que la ficha incluye minutos de actividad
- [x] 4.2 Redactar `02-de-los-sistemas-simbolicos-a-la-ia-generativa.md`, con la línea temporal en Markdown y las fechas en que se populariza cada nivel (años 50, años 90, 2012, 2022); añadir sus términos al glosario y rellenar su ficha; verificar que las fechas coinciden con la ficha del dibujo de la lección 03 en el diseño
- [x] 4.3 Redactar `04-predecir-la-siguiente-palabra.md`, con el ejemplo "El basilisco petrifica con su..." y su tabla de probabilidades en Markdown; añadir sus términos al glosario y rellenar su ficha (incluido si pedía dibujo o interacción); verificar que los `prerrequisitos` siguen el criterio conceptual
- [x] 4.4 **(autor)** Entregar las lecciones 01, 02 y 04 a los lectores y pasar sus formularios a `piloto.md`; verificar que cada lección tiene al menos un formulario de un lector no técnico
- [x] 4.5 Hacer la revisión temprana: completar las fichas de 01, 02 y 04 con el tiempo medido y las dificultades, aplicar las reglas de decisión y, si alguna se activa, ajustar la plantilla, la guía y las tres lecciones antes de seguir; verificar que `piloto.md` registra qué reglas se activaron y qué se cambió
- [x] 4.6 Redactar `00-si-nunca-has-usado-un-chatbot.md` (`herramienta`, `volatil`), decidida en la revisión temprana: qué es un chatbot, opciones de Estados Unidos, Europa y China, cómo funciona para el usuario, cómo empezar a usarlo y tipos de resultados; enlazarla desde la lección 01 en lugar de nombrar chatbots allí, y rellenar su ficha; verificar el escenario "Lecciones del módulo" y que la lección 01 ya no nombra chatbots concretos

## 5. Resto de lecciones del módulo

- [x] 5.1 Redactar `03-tipos-de-ia.md`, con el hueco y el texto alternativo de `img/03-tipos-de-ia.excalidraw.svg` y la aclaración de que situar la IA generativa dentro del aprendizaje profundo es una simplificación; glosario y ficha; verificar que no lleva como prerrequisito la lección 02 salvo que use un concepto suyo
- [x] 5.2 Redactar `05-tokens-como-lee-un-llm.md`, enlazando una herramienta externa de tokenización en lugar de una animación; glosario y ficha; verificar los `prerrequisitos` conceptuales y la métrica "¿Pedía movimiento o interacción?"
- [x] 5.3 Redactar `06-la-ventana-de-contexto.md`, con el hueco y el texto alternativo de `img/06-ventana-de-contexto.excalidraw.svg`, la premisa de la segunda ronda del gancho y las aclaraciones sobre el tamaño de las ventanas actuales y el resumen de mensajes antiguos; glosario y ficha; verificar que incluye `01-01-05` en `prerrequisitos`
- [x] 5.4 Redactar `07-alucinaciones.md`, conectando con las respuestas inventadas de la ronda 1 del gancho; glosario y ficha; verificar los `prerrequisitos` conceptuales
- [x] 5.5 Redactar `08-que-puede-y-que-no-puede-hacer-un-llm.md`, con el cierre del gancho: volver a las respuestas de la lección 01 y explicar sus diferencias y lo inventado con los conceptos del módulo; glosario y ficha; verificar el escenario "Cierre del gancho" y el escenario "Objetivo del módulo"
- [x] 5.6 Redactar `09-familias-de-modelos.md` (`estable`), con las categorías abiertos y cerrados, grandes y pequeños, de razonamiento y multimodales, sin nombres de modelos concretos; glosario y ficha; verificar que la ficha no registra fugas de volatilidad
- [x] 5.7 Redactar `10-quien-es-quien-hoy.md` (`herramienta`, `volatil`, con fecha `revisado`), con los modelos y proveedores concretos; glosario y ficha; verificar el escenario "Concepto y herramienta en el panorama de modelos"
- [x] 5.8 Redactar `11-impacto-en-el-trabajo.md`; glosario y ficha; verificar que no se solapa con el Módulo 6 ni con la Parte VII y anotar en la ficha los solapes detectados
- [x] 5.9 Redactar `12-impacto-en-la-sociedad.md`, de forma descriptiva y con enlaces al módulo o la parte donde se desarrolla cada fenómeno, sin adelantar su contenido; glosario y ficha; verificar el escenario "Límite del impacto en la sociedad". Excepción: "Energía y recursos" queda sin enlace porque el tema no tiene módulo; anotado en "Para el siguiente change" por decisión del autor
- [x] 5.10 Redactar `13-repaso.md` con `editorial/plantilla-repaso.md`, con al menos una pregunta por lección y las soluciones al final; verificar que cada lección 00 a 12 tiene al menos una pregunta

## 6. Dibujos de las lecciones 03 y 06

- [x] 6.1 Con el texto de la lección 03 cerrado, preparar el borrador en JSON importable de Excalidraw de `03-tipos-de-ia` según las fichas de las decisiones 7 y 8; verificar que se importa en Excalidraw y que las fechas coinciden con la lección 02. No hizo falta: el autor dibujó la lección 03 directamente en Excalidraw a partir de la ficha del diseño
- [x] 6.2 Con el texto de la lección 06 cerrado, preparar el borrador en JSON importable de `06-ventana-de-contexto`; verificar que se importa en Excalidraw y que la premisa coincide con la segunda ronda de la lección 01. No hizo falta: el autor dibujó la lección 06 directamente en Excalidraw a partir de la ficha del diseño
- [x] 6.3 **(autor)** Dibujar o pulir ambos dibujos y exportarlos con fondo transparente y la escena incluida a `curso/01-usar-la-ia/01-que-es-la-ia-hoy/img/`; verificar que cada `.excalidraw.svg` se reabre en Excalidraw y se lee en fondo claro y oscuro
- [x] 6.4 Insertar las imágenes en las lecciones 03 y 06 con su texto alternativo y anotar en `piloto.md` la experiencia de producirlas; verificar que las rutas de imagen resuelven y que el texto alternativo coincide con el del diseño o con su versión revisada

## 7. Índice del módulo y glosario

- [x] 7.1 Actualizar `curso/01-usar-la-ia/01-que-es-la-ia-hoy/README.md` con la lista ordenada de las 14 lecciones enlazadas, de la 00 a la 13; verificar que coincide con el escenario "Lecciones del módulo" y que ningún enlace está roto
- [x] 7.2 Revisar `curso/glosario.md`: orden alfabético, término en inglés y definición en todas las entradas, y enlaces desde las lecciones; verificar que el recuento de términos coincide con la suma de las fichas
- [x] 7.3 Revisar los `prerrequisitos` de las 14 lecciones como conjunto; verificar que todos usan identificadores `01-01-LL` existentes, que no hay ciclos y que ninguno es solo la lección anterior sin dependencia conceptual

## 8. Revisión final del piloto

- [ ] 8.1 **(autor)** Entregar el módulo completo a los lectores y pasar sus formularios a `piloto.md`; verificar que todas las lecciones tienen formularios. Pendiente: el módulo completo está entregado a los Lectores A y E, pero sus formularios no han llegado al cerrar el change. Se incorporan en el change del Módulo 2.
- [ ] 8.2 Completar las fichas con el tiempo medido y las dificultades, y hacer la revisión de módulo: cobertura (cada tema de la spec con lección y el repaso con una pregunta por lección), distribución de tamaños, solapes con el Módulo 6, la Parte V y la Parte VII, esfuerzo total y comparación de la velocidad de referencia de 150 palabras por minuto con el tiempo medido; verificar que `piloto.md` recoge cada punto. Pendiente en parte: hechas la cobertura, la distribución de tamaños, los solapes y el esfuerzo total. Faltan los tiempos y las dificultades de los lectores en las fichas y la comparación de la velocidad de lectura, que se hacen en el change del Módulo 2.
- [ ] 8.3 Aplicar las reglas de decisión del diseño y registrar en `piloto.md` cada señal activada y la decisión tomada; si una decisión cambia la lista de lecciones, actualizar la delta de `parte-1-usar-la-ia`; verificar que cada señal activada tiene su decisión. Pendiente en parte: evaluadas y registradas las reglas que dependen de las fichas. Faltan las dos que dependen de los formularios (términos no entendidos y velocidad de lectura), que se evalúan en el change del Módulo 2.
- [ ] 8.4 Incorporar las reglas nuevas a las deltas de las specs transversales, a la guía de estilo y a las plantillas, y aplicarlas a las lecciones del módulo; verificar que ninguna lección incumple las reglas añadidas. Pendiente en parte: incorporadas y aplicadas las reglas del glosario, de prerrequisitos y de imágenes. Las que salgan de los formularios se incorporan en el change del Módulo 2.
- [x] 8.5 Decidir el tipo de fichero definitivo de los diagramas y actualizar el requisito "Imágenes y diagramas" de la delta de `estructura-curso` y la guía de estilo; verificar que ambos dicen lo mismo y dejan de presentar el reparto como provisional
- [x] 8.6 Escribir la sección "Para el siguiente change" de `piloto.md`, con las estimaciones para los Módulos 2 a 6, los solapes encontrados y los temas aplazados; verificar que incluye los temas fuera de alcance de la propuesta
- [x] 8.7 Comprobación de integración: `openspec validate desarrollar-p1-m1-que-es-la-ia-hoy` sin errores, ningún enlace roto entre lecciones, `README.md`, glosario y `proyectos/`, y ninguna mención al SRD fuera de las specs pendientes de archivar

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change para consolidar las deltas de `estilo-editorial`, `estructura-curso` y `parte-1-usar-la-ia` en `openspec/specs/`.
- Siguiente change sugerido: el del Módulo 2 de la Parte I, partiendo de la sección "Para el siguiente change" de `piloto.md`.
