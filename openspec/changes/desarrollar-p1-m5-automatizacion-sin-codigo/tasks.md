# Tareas

Las tareas marcadas con **(autor)** las hace el autor del curso; el resto las prepara Claude y las
revisa el autor. Las tareas del autor se desglosan, una por lección y lector y una por esquema, en
`manual-tasks.md`.

## 1. Preparación

- [ ] 1.1 Crear `piloto.md` en la carpeta del change con la ficha de lección del Módulo 4 (incluidas las filas "Datos de producto comprobados" y "Tiempo del esquema de pantalla"), las reglas de decisión del Módulo 4 más la nueva de la decisión 6 del diseño, el formulario del lector, los Lectores A y E, una sección para las fichas de los esquemas de pantalla, una sección "Plataforma de la práctica" y las secciones de revisión final y "Para el siguiente change"; verificar que no tiene sección de revisión temprana
- [ ] 1.2 Añadir a `manual-tasks.md` la sección del Módulo 5 con una tarea por lección y lector para entregar y recoger formularios, una por lección para la revisión del autor, una por esquema de pantalla y una para hacer la práctica y anotar el tiempo, con su identificador `01-05-LL`
- [ ] 1.3 Cambiar la sección "Código" de `curso/01-usar-la-ia/05-automatizacion-sin-codigo/README.md` para que diga que el módulo no tiene código; verificar que no enlaza una carpeta vacía

## 2. Lecciones

Cada tarea:

- redacta la lección con la plantilla;
- añade sus términos al glosario;
- rellena su ficha en `piloto.md`;
- verifica sus `prerrequisitos` conceptuales.

En las lecciones de herramienta, además:

- comprobar las plataformas en la ayuda oficial;
- rellenar la fila "Datos de producto comprobados" con la fecha y la fuente;
- escribir la ficha del esquema de pantalla, si lo hay;
- verificar el escenario "Concepto y herramienta en las plataformas y el paso con LLM".

En todas, verificar el escenario "Datos que pasan por el flujo" si la lección conecta cuentas o envía datos a un LLM.

- [ ] 2.1 Redactar `01-que-tareas-se-pueden-automatizar.md` con los criterios y la diferencia entre automatización, tarea programada y agente; enlazar 01-02-19 y 01-04-01 sin repetirlas; verificar los escenarios "Objetivo del módulo", "Reconocer una tarea automatizable" y "Sin repetir los Módulos 2 a 4"
- [ ] 2.2 Redactar `02-disparadores-pasos-y-acciones.md` con su diagrama en Mermaid y el flujo de propuestas de criatura dibujado
- [ ] 2.3 Redactar `03-plataformas-de-flujos.md`, con cómo se cobra cada ejecución y qué datos salen de las cuentas conectadas; enlazar el Módulo 6
- [ ] 2.4 Redactar `04-las-plataformas-de-flujos-de-hoy.md` (`herramienta`), con al menos una plataforma europea y los límites del plan gratuito; anotar en `piloto.md` qué plataformas admiten gratis un disparador, un paso con LLM y una acción sin instalar nada
- [ ] 2.5 Redactar `05-un-paso-con-llm.md`; el *prompt* del ejemplo pide una salida con formato fijo y enlaza 01-03-05; verificar el escenario "Salida del LLM que el flujo puede usar"
- [ ] 2.6 Redactar `06-el-paso-con-llm-en-las-plataformas-de-hoy.md` (`herramienta`); nombrar los pasos de agente y enlazar la Parte VI, Módulo 12; elegir la plataforma de la práctica y anotar en `piloto.md` la decisión, si hace falta una clave de API y si su nivel gratuito se puede usar desde la Unión Europea
- [ ] 2.7 Redactar `07-cuando-el-flujo-falla.md` con el diagrama de la ruta de error; verificar el escenario "Manejo de errores básico"
- [ ] 2.8 Redactar `08-el-punto-de-control-humano-en-un-flujo.md` con el diagrama de la rama de aprobación; enlazar el término del glosario y 01-04-04 sin redefinirlos; verificar el escenario "Punto de control humano en un flujo"
- [ ] 2.9 Redactar `09-crea-tu-automatizacion.md` (`practica`) con los cinco pasos de la decisión 3, el flujo de propuestas de criatura como opción por defecto, el aviso "Si trabajas con tu propio mundo..." y el recuadro "En tu empresa, esto es..."; según lo anotado en la 2.6, añadir o no el aviso de plan de pago y las reglas de la clave de API; ficha con el tiempo de actividad estimado; verificar los escenarios "Gancho práctico", "Práctica con plan gratuito" y "Práctica sobre una tarea propia"
- [ ] 2.10 Si la práctica necesita una clave de API, añadir a `editorial/guia-de-estilo.md` la regla de cómo pedirla y guardarla sin programar; si no, anotarlo en `piloto.md` y no tocar la guía
- [ ] 2.11 Redactar `10-repaso.md` con `editorial/plantilla-repaso.md`, con al menos una pregunta por lección y las soluciones al final; verificar que cada lección de la 01 a la 09 tiene al menos una pregunta

## 3. Cierre del módulo

- [ ] 3.1 Actualizar el `README.md` del módulo con la lista de las 10 lecciones enlazadas en sus cuatro bloques y la sección "Términos clave"; verificar que la lista coincide con el escenario "Lecciones del módulo"
- [ ] 3.2 Añadir al párrafo de `proyectos/el-bestiario/README.md` que cita los Módulos 3 y 4 una frase sobre el flujo de propuestas de criatura del Módulo 5; verificar que ningún enlace está roto
- [ ] 3.3 Revisar el glosario y los enlaces de primera aparición; verificar:
  - el orden alfabético;
  - que cada término nuevo tiene inglés y definición;
  - que el recuento coincide con la suma de las fichas;
  - que cada término se enlaza una sola vez en el módulo.
- [ ] 3.4 Revisar los `prerrequisitos`, el tipo y la volatilidad de las 10 lecciones; verificar:
  - que usan identificadores existentes y no hay ciclos;
  - que se cumplen los escenarios "Concepto y herramienta en las plataformas y el paso con LLM" y "Lecciones de concepto sin producto".
- [ ] 3.5 Revisar los enlaces a la Parte VI y al Módulo 6; verificar el escenario "Sin adelantar la Parte VI"

## 4. Revisión final

- [ ] 4.1 **(autor)** Dibujar los esquemas de pantalla a partir de sus fichas, hacer la práctica y entregar el módulo a los lectores, pasando sus formularios a `piloto.md`, según `manual-tasks.md`; verificar que cada lección tiene sus formularios o que se anota cuáles faltan
- [ ] 4.2 Completar las fichas con los tiempos y las dificultades, aplicar las reglas de decisión y registrar cada señal activada con su decisión; si una decisión cambia la lista de lecciones, actualizar la delta de `parte-1-usar-la-ia`; verificar que cada señal activada tiene su decisión
- [ ] 4.3 Escribir "Para el siguiente change" en `piloto.md`, con la estimación para el Módulo 6, los solapes y los temas aplazados; verificar que incluye los temas fuera de alcance de la propuesta
- [ ] 4.4 Comprobación de integración: `openspec validate desarrollar-p1-m5-automatizacion-sin-codigo` sin errores y ningún enlace ni ancla rota en `curso/`, `proyectos/` y el `README.md` raíz

## Seguimiento del flujo

- Revisar el piloto con el autor antes de archivar.
- Archivar el change, después de los changes de los Módulos 2 a 4, para consolidar la delta de `parte-1-usar-la-ia` en `openspec/specs/`.
- Siguiente change sugerido: el del Módulo 6 de la Parte I.
