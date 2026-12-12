# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso; el resto las prepara Claude y las
revisa el autor. Las tareas del autor se desglosan, una por lección y lector y una por esquema, en
`manual-tasks.md`.

## 1. Preparación

- [x] 1.1 Crear `piloto.md` en la carpeta del change con la ficha de lección del Módulo 2 (incluidas las filas "Datos de producto comprobados" y "Tiempo del esquema de pantalla"), las reglas de decisión, el formulario del lector, los Lectores A y E, una sección para las fichas de los esquemas de pantalla y las secciones de revisión final y "Para el siguiente change"; verificar que no tiene sección de revisión temprana
- [x] 1.2 Añadir a `manual-tasks.md` la sección del Módulo 4 con una tarea por lección y lector para entregar y recoger formularios, una por lección para la revisión del autor y una por esquema de pantalla, con su identificador `01-04-LL`
- [x] 1.3 Cambiar la sección "Código" de `curso/01-usar-la-ia/04-agentes-desde-el-usuario/README.md` para que diga que el módulo no tiene código; verificar que no enlaza una carpeta vacía

## 2. Guía del mundo

- [x] 2.1 Crear `proyectos/el-bestiario/guia/_plantilla.md` con las secciones de la decisión 4 del diseño, la separación entre tradición y juego en cada capítulo de región y qué secciones reparte el orquestador entre subagentes; verificar que enlaza el canon y las fichas sin copiarlos
- [x] 2.2 Enlazar la plantilla desde el párrafo de `proyectos/el-bestiario/README.md` que anuncia la guía; verificar que ningún enlace está roto

## 3. Lecciones

Cada tarea redacta la lección con la plantilla, añade sus términos al glosario, rellena su ficha en `piloto.md` y verifica sus `prerrequisitos` conceptuales. En las lecciones de herramienta, además: comprobar los productos con búsqueda web, rellenar la fila "Datos de producto comprobados" con la fecha y la fuente, escribir la ficha del esquema de pantalla si lo hay y verificar el escenario "Concepto y herramienta por tipo de agente".

- [x] 3.1 Redactar `01-del-chat-al-agente.md`; enlazar *agente* y *herramienta* al glosario en su primera aparición del módulo y las lecciones 01-01-08, 01-02-11 y 01-02-19 sin repetirlas; verificar el escenario "Sin repetir los Módulos 1 a 3"
- [x] 3.2 Redactar `02-el-bucle-interno-observar-razonar-actuar.md` con su diagrama en Mermaid
- [x] 3.3 Redactar `03-el-bucle-externo-planificar-revisar-repetir.md` con el diagrama de los dos bucles; verificar el escenario "Bucle interno y externo"
- [x] 3.4 Redactar `04-autonomia-y-control.md`; nombrar la inyección de *prompt* desde el punto de vista del usuario y enlazar el Módulo 6 y la Parte VI, Módulo 13, sin explicarlos
- [x] 3.5 Redactar `05-agentes-de-navegador.md`
- [x] 3.6 Redactar `06-los-agentes-de-navegador-de-hoy.md` (`herramienta`)
- [x] 3.7 Redactar `07-agentes-de-uso-del-ordenador.md`, con el modo agente de los *chatbots* como caso
- [x] 3.8 Redactar `08-los-agentes-de-uso-del-ordenador-de-hoy.md` (`herramienta`)
- [x] 3.9 Redactar `09-agentes-de-codigo.md`, desde el punto de vista de quien no programa
- [x] 3.10 Redactar `10-los-agentes-de-codigo-de-hoy.md` (`herramienta`); si un producto exige el terminal, decirlo y ofrecer en "Pruébalo" la opción web
- [x] 3.11 Redactar `11-orquestacion-y-subagentes.md` con su diagrama en Mermaid; enlazar la Parte VI, Módulo 12, sin explicar sus patrones
- [x] 3.12 Redactar `12-los-subagentes-en-los-agentes-de-hoy.md` (`herramienta`); anotar en `piloto.md` si algún producto con subagentes funciona en un plan gratuito y cuál se usa como ejemplo principal en la práctica
- [x] 3.13 Redactar `13-cuando-el-bucle-falla.md`; verificar los escenarios "Objetivo del módulo" y "Reconocer un bucle atascado"
- [x] 3.14 Redactar `14-tareas-largas.md`; enlazar las tareas programadas (01-02-19) y el Módulo 5 sin adelantarlo
- [x] 3.15 Redactar `15-crea-la-guia-de-el-bestiario.md` (`practica`) con los cuatro pasos de la decisión 3, el aviso "Si trabajas con tu propio mundo..." y el recuadro "En tu empresa, esto es..."; explicada con un agente con subagentes; según lo anotado en la 3.12, añadir o no el aviso de plan de pago, que enlaza la lección 16 sin describir la alternativa; ficha con el tiempo de actividad estimado; verificar los escenarios "Gancho práctico", "Guía del mundo en la práctica" y "Práctica con subagentes de pago"
- [x] 3.16 Redactar `16-sin-plan-de-pago-haz-tu-de-orquestador.md` (`practica`, opcional) con la alternativa gratuita de la decisión 3, los mismos `prerrequisitos` que la 15 y el mismo paso final de comprobación con el canon; ficha con el tiempo de actividad estimado; verificar el escenario "Alternativa gratuita opcional"
- [x] 3.17 Añadir a la sección "Servicios de pago en las prácticas" de `editorial/guia-de-estilo.md` que la alternativa gratuita puede ir en una lección opcional de práctica enlazada desde el aviso
- [x] 3.18 Redactar `17-repaso.md` con `editorial/plantilla-repaso.md`, con al menos una pregunta por lección y las soluciones al final; verificar que cada lección de la 01 a la 15 tiene al menos una pregunta y que ninguna pregunta exige haber hecho la lección opcional 16

## 4. Cierre del módulo

- [x] 4.1 Actualizar el `README.md` del módulo con la lista de las 17 lecciones enlazadas en sus cuatro bloques, con la 16 marcada como opcional y la sección "Términos clave"; verificar que la lista coincide con el escenario "Lecciones del módulo"
- [x] 4.2 Revisar el glosario y los enlaces de primera aparición; verificar el orden alfabético, que cada término nuevo tiene inglés y definición, que el recuento coincide con la suma de las fichas y que cada término se enlaza una sola vez en el módulo
- [x] 4.3 Revisar los `prerrequisitos`, el tipo y la volatilidad de las 17 lecciones; verificar que usan identificadores existentes, que no hay ciclos y que se cumplen los escenarios "Concepto y herramienta por tipo de agente" y "Lecciones de concepto sin producto"
- [x] 4.4 Revisar los enlaces a la Parte VI; verificar el escenario "Sin adelantar la construcción de agentes"

## 5. Revisión final

- [ ] 5.1 **(autor)** Dibujar los esquemas de pantalla a partir de sus fichas y entregar el módulo a los lectores, pasando sus formularios a `piloto.md`, según `manual-tasks.md`; verificar que cada lección tiene sus formularios o que se anota cuáles faltan
- [ ] 5.2 Completar las fichas con los tiempos y las dificultades, aplicar las reglas de decisión y registrar cada señal activada con su decisión; si una decisión cambia la lista de lecciones, actualizar la delta de `parte-1-usar-la-ia`; verificar que cada señal activada tiene su decisión
- [ ] 5.3 Escribir "Para el siguiente change" en `piloto.md`, con las estimaciones para los Módulos 5 y 6, los solapes y los temas aplazados; verificar que incluye los temas fuera de alcance de la propuesta
- [ ] 5.4 Comprobación de integración: `openspec validate desarrollar-p1-m4-agentes-desde-el-usuario` sin errores y ningún enlace ni ancla rota en `curso/`, `proyectos/` y el `README.md` raíz

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change, después del change del Módulo 3, para consolidar la delta de `parte-1-usar-la-ia` en `openspec/specs/`.
- Siguiente change sugerido: el del Módulo 5 de la Parte I.
