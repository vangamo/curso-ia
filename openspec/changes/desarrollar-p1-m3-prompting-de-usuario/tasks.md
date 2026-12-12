# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso; el resto las prepara Claude y las
revisa el autor. Las tareas del autor se desglosan, una por lección y lector, en `manual-tasks.md`.

## 1. Preparación

- [x] 1.1 Crear `piloto.md` en la carpeta del change con la ficha de lección del Módulo 2 sin las filas de productos y esquemas, las reglas de decisión, el formulario del lector, los lectores A y E y las secciones de revisión final y "Para el siguiente change"; verificar que no tiene sección de revisión temprana
- [x] 1.2 Añadir a `manual-tasks.md` la sección del Módulo 3 con una tarea por lección y lector para entregar y recoger formularios, y una por lección para la revisión del autor, con su identificador `01-03-LL`
- [x] 1.3 Cambiar la sección "Código" de `curso/01-usar-la-ia/03-prompting-de-usuario/README.md` para que diga que el módulo no tiene código; verificar que no enlaza una carpeta vacía

## 2. Ficha de criatura

- [x] 2.1 Crear `proyectos/el-bestiario/criaturas/_plantilla.md` con los campos de la decisión 3 del diseño, los valores admitidos de cada campo cerrado y la fórmula orientativa del nivel de desafío; verificar que cubre todos los campos del requisito "Campos de la ficha de criatura"
- [x] 2.2 Redactar las fichas de las 22 criaturas del canon en `proyectos/el-bestiario/criaturas/<id>.md`, con la descripción y los rasgos sacados del canon y de sus fuentes, y los atributos de juego según la fórmula; anotar en `piloto.md` los valores añadidos a la plantilla y las dudas de fuente; verificar que hay una ficha por criatura, que todos los campos cerrados usan valores admitidos y que ningún nivel se aparta de la fórmula más de 2 puntos
- [x] 2.3 Actualizar `proyectos/el-bestiario/README.md` para enlazar cada ficha y la plantilla, quitar la frase que dice que los atributos no están fijados y explicar la diferencia entre `tradicion` y `juego`; añadir la ficha de criatura a la sección del canon de `editorial/guia-de-estilo.md`; verificar que ningún enlace está roto

## 3. Lecciones

Cada tarea redacta la lección con la plantilla, añade sus términos al glosario, rellena su ficha en `piloto.md` y verifica sus `prerrequisitos` conceptuales.

- [x] 3.1 Redactar `01-anatomia-de-un-buen-prompt.md`; enlazar *prompt* al glosario en su primera aparición del módulo y la lección 01-02-03; verificar que presenta las cinco piezas sin desarrollar cada una
- [x] 3.2 Redactar `02-rol-y-tarea.md`
- [x] 3.3 Redactar `03-contexto.md`; enlazar la ventana de contexto (01-01-06) y los proyectos (01-02-01) sin repetirlos
- [x] 3.4 Redactar `04-ejemplos.md`
- [x] 3.5 Redactar `05-formato-de-salida.md`, con la ficha de criatura como ejemplo de estructura fija
- [x] 3.6 Redactar `06-iterar-sobre-las-respuestas.md`; enlazar "Familias de modelos" (01-01-09) para los modelos de razonamiento; verificar el escenario "Objetivo del módulo"
- [x] 3.7 Redactar `07-errores-comunes.md`
- [x] 3.8 Redactar `08-tu-biblioteca-de-prompts.md`; enlazar las lecciones del Módulo 2 donde se guardan instrucciones y proyectos, y el módulo de *prompt engineering* programático de la Parte V sin explicarlo; verificar el escenario "Sin adelantar el prompting programático"
- [x] 3.9 Redactar `09-crea-tu-biblioteca-de-prompts.md` (`practica`) con los tres pasos de la decisión 2, el aviso "Si trabajas con tu propio mundo..." y el recuadro "En tu empresa, esto es..."; ficha con el tiempo de actividad estimado; verificar los escenarios "Gancho práctico" y "Ficha de criatura en la práctica" y que la lección enlaza las fichas sin copiarlas
- [x] 3.10 Redactar `10-repaso.md` con `editorial/plantilla-repaso.md`, con al menos una pregunta por lección y las soluciones al final; verificar que cada lección de la 01 a la 09 tiene al menos una pregunta

## 4. Cierre del módulo

- [x] 4.1 Actualizar el `README.md` del módulo con la lista de las 10 lecciones enlazadas y la sección "Términos clave"; verificar que la lista coincide con el escenario "Lecciones del módulo"
- [x] 4.2 Revisar el glosario y los enlaces de primera aparición; verificar el orden alfabético, que cada término nuevo tiene inglés y definición, que el recuento coincide con la suma de las fichas y que cada término se enlaza una sola vez en el módulo
- [x] 4.3 Revisar los `prerrequisitos` de las 10 lecciones; verificar que usan identificadores existentes, que no hay ciclos y que todas las lecciones son `estable`

## 5. Revisión final

- [ ] 5.1 **(autor)** Entregar el módulo a los lectores y pasar sus formularios a `piloto.md`, según `manual-tasks.md`; verificar que cada lección tiene sus formularios o que se anota cuáles faltan
- [ ] 5.2 Completar las fichas con los tiempos y las dificultades, aplicar las reglas de decisión y registrar cada señal activada con su decisión; si una decisión cambia la lista de lecciones, actualizar la delta de `parte-1-usar-la-ia`; verificar que cada señal activada tiene su decisión
- [ ] 5.3 Escribir "Para el siguiente change" en `piloto.md`, con las estimaciones para los Módulos 4 a 6, los solapes y los temas aplazados; verificar que incluye los temas fuera de alcance de la propuesta
- [ ] 5.4 Comprobación de integración: `openspec validate desarrollar-p1-m3-prompting-de-usuario` sin errores y ningún enlace ni ancla rota en `curso/`, `proyectos/` y el `README.md` raíz

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change para consolidar las deltas de `parte-1-usar-la-ia` y `proyecto-el-bestiario` en `openspec/specs/`.
- Siguiente change sugerido: el del Módulo 4 de la Parte I.
