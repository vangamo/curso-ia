---
id: 01-04-17
titulo: 'Repaso: Agentes desde el usuario'
parte: 01
modulo: 04
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-04-01, 01-04-02, 01-04-03, 01-04-04, 01-04-05, 01-04-06, 01-04-07, 01-04-08, 01-04-09, 01-04-10, 01-04-11, 01-04-12, 01-04-13, 01-04-14, 01-04-15]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Agentes desde el usuario

## Qué vas a repasar

- [Del chat al agente](01-del-chat-al-agente.md): un agente da varios pasos por su cuenta para cumplir
  un encargo.
- [El bucle interno](02-el-bucle-interno-observar-razonar-actuar.md): observar, razonar y actuar con una
  herramienta, en cada paso.
- [El bucle externo](03-el-bucle-externo-planificar-revisar-repetir.md): planificar, revisar el
  resultado y decidir si repetir.
- [Autonomía y control](04-autonomia-y-control.md): niveles de autonomía, puntos de control humano,
  permisos e instrucciones escondidas.
- [Agentes de navegador](05-agentes-de-navegador.md) y
  [los de hoy](06-los-agentes-de-navegador-de-hoy.md): actuar en páginas web, en tu navegador o en uno
  remoto.
- [Agentes de uso del ordenador](07-agentes-de-uso-del-ordenador.md) y
  [los de hoy](08-los-agentes-de-uso-del-ordenador-de-hoy.md): archivos, programas y pantalla, en un
  ordenador virtual o en el tuyo.
- [Agentes de código](09-agentes-de-codigo.md) y [los de hoy](10-los-agentes-de-codigo-de-hoy.md):
  escribir, ejecutar y corregir programas, también sin programar.
- [Orquestación y subagentes](11-orquestacion-y-subagentes.md) y
  [los de hoy](12-los-subagentes-en-los-agentes-de-hoy.md): repartir un encargo entre agentes con
  contexto propio.
- [Cuando el bucle falla](13-cuando-el-bucle-falla.md): las cuatro señales de atasco y qué hacer.
- [Tareas largas](14-tareas-largas.md): etapas, documento de estado, revisión a mitad y cuota.
- [Crea la guía de El Bestiario](15-crea-la-guia-de-el-bestiario.md): un encargo repartido entre
  subagentes y comprobado con el canon.

## La idea clave

Un agente encadena acciones (el bucle interno) y revisa lo que consigue (el bucle externo). Tu trabajo
cambia: das un encargo con su criterio de terminado, decides cuánta autonomía y qué permisos le das,
vigilas las señales de atasco y compruebas el resultado.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. ¿Cuál de estas tareas encargarías a un agente y cuál a un chat? a) Reescribir un párrafo en un tono
   más formal. b) Comparar las condiciones de cinco seguros de hogar en sus webs y preparar una tabla.
2. Ves en la lista de acciones de un agente: "Buscando...", "Leyendo...", "Leyendo...", "He revisado el
   borrador y falta el precio del tercer proveedor; voy a buscarlo", "Buscando...". ¿Qué líneas son
   acciones del bucle interno y cuál es una iteración del bucle externo?
3. Un agente dice "He comprobado todas las citas", pero no ha hecho ninguna acción después de redactar.
   ¿Qué ha fallado y qué incluirías en el encargo para evitarlo?
4. Vas a pedir a un agente que prepare la reserva de un hotel para un viaje de trabajo. ¿Dónde pondrías
   el punto de control humano y qué permisos le darías?
5. ¿Qué es una inyección de *prompt* y por qué es más peligrosa en un agente de navegador que usa tus
   sesiones abiertas?
6. ¿Qué diferencia hay entre que un agente de navegador trabaje en tu navegador o en uno remoto?
7. Lees que un producto permite que un agente haga tareas en el navegador por ti, pero no encuentras el
   botón. ¿Qué dos cosas comprobarías en su ayuda antes de pensar que es un error?
8. ¿Cuándo usarías un agente de uso del ordenador que trabaja en tu equipo en lugar de uno que trabaja en
   un ordenador virtual, y qué precaución tomarías?
9. Un agente de código te entrega una calculadora de presupuestos que "funciona". ¿Cómo la pruebas sin
   leer el código?
10. Si no programas, ¿por qué tipo de agente de código empezarías y por qué no por uno de terminal?
11. ¿Por qué un orquestador mantiene su contexto pequeño aunque el trabajo total sea enorme?
12. ¿Repartirías entre subagentes la redacción de un discurso de cinco minutos? ¿Y la ficha de cuarenta
    productos de un catálogo? ¿Por qué?
13. ¿Qué producto de la lección de subagentes te deja ver el trabajo de cada subagente, y por qué es útil
    para aprender?
14. Un agente lleva ocho intentos de arreglar el mismo error al abrir un archivo, cada vez de una forma
    distinta. ¿Qué señal es, en qué bucle está y qué harías?
15. ¿Qué tres apartados tiene un documento de estado y para qué sirve en una tarea que dura varios días?
16. En la práctica, la guía dice que los troles se convierten en piedra con el sol. ¿Qué haces?

### Reto

Escribe un encargo para que un agente con subagentes prepare un **dosier de encuentros** de *El
Bestiario*: un encuentro por criatura de dos regiones a tu elección, con lugar, qué ven los jugadores,
qué hace la criatura y una forma de vencerla o evitarla que salga de sus rasgos. El encargo debe incluir
el criterio de división, el formato común, el nivel de autonomía que elegirías y la comprobación final
con las fichas. Puedes reutilizar el *prompt* de encuentros del repaso del Módulo 3. Si no tienes un plan
con subagentes, hazlo con una conversación por región, como en la lección opcional
[Sin plan de pago: haz tú de orquestador](16-sin-plan-de-pago-haz-tu-de-orquestador.md).

## Resumen

- Un agente da varios pasos por su cuenta; el chat sigue siendo mejor para lo que cabe en una respuesta.
- El bucle interno ejecuta acciones; el externo planifica, revisa y decide si repetir.
- Controla al agente con permisos limitados y puntos de control antes de lo difícil de deshacer.
- Los agentes de navegador, de uso del ordenador y de código se diferencian en dónde actúan.
- Reparte entre subagentes lo que tiene partes independientes, vigila las señales de atasco y comprueba
  siempre el resultado.

## Siguiente lección

[Módulo 5. Automatización sin código](../05-automatizacion-sin-codigo/README.md)

## Soluciones

1. **a) A un chat**: cabe en una respuesta. **b) A un agente**: necesita visitar cinco webs, buscar las
   condiciones en cada una y reunirlas. Lo explica [Del chat al agente](01-del-chat-al-agente.md).
2. **"Buscando..." y "Leyendo..." son acciones del bucle interno**: cada una es un paso con una
   herramienta. **"He revisado el borrador y falta el precio..."** es una iteración del bucle externo:
   revisa el resultado contra el encargo y decide volver a trabajar. Lo explican
   [El bucle interno](02-el-bucle-interno-observar-razonar-actuar.md) y
   [El bucle externo](03-el-bucle-externo-planificar-revisar-repetir.md).
3. **La revisión del bucle externo se ha dado por buena sin hacerla.** En el encargo, un criterio que
   obligue a actuar: "Antes de entregar, lista cada cita junto a la frase de la fuente en la que se
   basa". Así la revisión deja rastro y la puedes comprobar.
4. **El punto de control, antes de pagar o confirmar la reserva**: el agente compara y lo deja todo a un
   clic, y tú revisas fechas, nombres y precio. **Permisos**: solo los necesarios para buscar y preparar
   la reserva, sin acceso a tu correo ni a tu banco. Lo explica
   [Autonomía y control](04-autonomia-y-control.md).
5. **Es un texto escondido en lo que lee el agente que intenta darle órdenes**, como reenviar datos.
   Con tus sesiones abiertas, el agente puede leer una página maliciosa mientras tiene acceso a tu correo
   o a otras cuentas, así que una orden escondida puede tener efecto real.
6. **En tu navegador**, usa tus sesiones: puede hacer tareas en tus cuentas, pero también todo lo que tu
   navegador puede hacer. **En uno remoto**, empieza sin sesiones y separado de tus cuentas: más seguro,
   y puedes apagar tu equipo. Lo explica [Agentes de navegador](05-agentes-de-navegador.md).
7. **El plan**, porque casi todos son de pago, y **el país**, porque algunos solo están en ciertos países.
   Lo viste en [Los agentes de navegador de hoy](06-los-agentes-de-navegador-de-hoy.md).
8. **Cuando la tarea necesita un programa o unos archivos que solo tienes tú** o que no quieres subir.
   **Precaución**: dar permiso solo para esa aplicación o esa carpeta, nunca para todo el equipo ni para
   la banca. Lo explica [Agentes de uso del ordenador](07-agentes-de-uso-del-ordenador.md).
9. **Usándola con casos normales y casos raros**: un ejemplo cuyo resultado conoces, un campo vacío, un
   número negativo, un decimal. Cada fallo, un cambio pedido de uno en uno. Lo explica
   [Agentes de código](09-agentes-de-codigo.md).
10. **Por una web que construye aplicaciones**, donde describes la aplicación y la ves funcionando, sin
    tocar tus archivos. Un agente de terminal pide aprobar órdenes que no sabrías evaluar y trabaja sobre
    tu ordenador. Lo explica [Los agentes de código de hoy](10-los-agentes-de-codigo-de-hoy.md).
11. **Porque cada subagente trabaja con su propio contexto y solo le devuelve un resultado resumido.** El
    orquestador no ve todo lo que leyó cada subagente. Lo explica
    [Orquestación y subagentes](11-orquestacion-y-subagentes.md).
12. **El discurso, no**: es corto y lo difícil es la coherencia del conjunto. **Las cuarenta fichas,
    sí**: son partes independientes, numerosas y con el mismo formato.
13. **Kimi Agent Swarm.** Ver cada subagente con sus acciones permite reconocer el orquestador, el
    reparto y los dos bucles en un sistema real. Lo viste en
    [Los subagentes en los agentes de hoy](12-los-subagentes-en-los-agentes-de-hoy.md).
14. **Gira sobre el mismo error**, en el bucle externo. **Detenlo** y mira tú el error, porque la causa
    puede estar fuera de su alcance, como un archivo vacío; después, reformula el encargo. Lo explica
    [Cuando el bucle falla](13-cuando-el-bucle-falla.md).
15. **Plan, hecho, y decisiones y pendientes.** Te dice cómo va la tarea, ayuda al agente cuando su
    contexto se llena y permite retomar la tarea otro día, o con otro agente, sin repetir trabajo. Lo
    explica [Tareas largas](14-tareas-largas.md).
16. **Compruebas la [ficha de los troles](../../../proyectos/el-bestiario/criaturas/troles.md)**: solo dice
    que temen la luz del sol. Das una instrucción al orquestador para que encargue de nuevo ese capítulo
    con la corrección y repita las comprobaciones finales, sin editarlo a mano. Lo explica el paso 4 de
    la [práctica](15-crea-la-guia-de-el-bestiario.md).
