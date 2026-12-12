---
id: 01-04-05
titulo: 'Agentes de navegador'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-02, 01-04-04]
volatilidad: estable
revisado: 2026-12
---

# Agentes de navegador

## Qué vas a aprender

- Qué es un agente de navegador y qué puede hacer en una página web que no hace una búsqueda.
- Dónde trabaja: en tu propio navegador o en uno remoto, y qué cambia en cada caso.
- Para qué tareas compensa y cuáles conviene hacer tú.

## La idea clave

Un **[agente de navegador](../../glosario.md#a)** usa páginas web como lo harías tú: las abre, lee lo que
aparece, hace clic, escribe en los formularios y pasa de una página a otra. Una búsqueda web solo lee;
un agente de navegador también actúa. Por eso sirve para tareas que hoy haces a mano en la web, y por eso
necesita más control.

## Explicación

### Más allá de la búsqueda

La [búsqueda web](../02-chatbots-y-asistentes/07-busqueda-web.md) del Módulo 2 consulta unas cuantas
páginas y responde con lo que encuentra. No toca nada: no hace clic, no rellena, no inicia sesión. Para
muchas tareas eso no basta. Comparar el precio final de tres tiendas obliga a añadir el producto al
carrito, porque los gastos de envío solo aparecen al final. Pedir cita en un organismo obliga a elegir
una oficina, un día y una hora en varios desplegables.

Un agente de navegador hace ese trabajo. Su [bucle interno](02-el-bucle-interno-observar-razonar-actuar.md)
tiene herramientas de navegación: abrir una dirección, mirar la página, hacer clic en un elemento,
escribir en un campo, desplazarse, volver atrás, abrir una pestaña.

### Cómo "ve" la página

Para decidir dónde hacer clic, el agente necesita saber qué hay en la página. Lo consigue de dos formas,
que muchos productos combinan:

- **Leyendo la estructura de la página**: los textos, los botones, los enlaces y los campos de los
  formularios, tal como los describe el código de la página.
- **Mirando una captura de la pantalla**, con un modelo que entiende imágenes, como haría una persona.

Cuando una página está bien hecha, las dos formas funcionan. Cuando una página es confusa, tiene
ventanas que aparecen de golpe o botones sin texto, el agente se equivoca más, igual que se equivocaría
una persona que la usa por primera vez.

### Dónde trabaja: tu navegador o uno remoto

Hay dos formas de dar un navegador a un agente, y la diferencia importa:

| | En tu navegador | En un navegador remoto |
| --- | --- | --- |
| Dónde | Tu ordenador, con una extensión o un navegador que trae el agente | Un ordenador en la nube del proveedor |
| Sesiones | Usa las que tienes abiertas: tu correo, tus tiendas, tu trabajo | Empieza sin sesiones; tienes que iniciarlas tú si hacen falta |
| Ventaja | Puede hacer tareas en tus cuentas sin pedirte contraseñas | Separado de tus cuentas; puedes apagar el ordenador mientras trabaja |
| Riesgo | Todo lo que tu navegador puede hacer, el agente también puede hacerlo | Menor, pero lo que hagas dentro queda en un ordenador ajeno |

Con el navegador propio, la lección [Autonomía y control](04-autonomia-y-control.md) se vuelve muy
concreta: un agente que navega con tus sesiones abiertas puede leer páginas desconocidas mientras tiene
acceso a tu correo. Es la situación en la que la inyección de *prompt* es más peligrosa. Una costumbre
sensata es usar un perfil de navegador separado para el agente, solo con las sesiones que necesita la
tarea.

### Para qué sirve

Las tareas que mejor encajan tienen tres rasgos: se hacen en páginas web, son repetitivas o largas, y el
resultado se puede comprobar. Por ejemplo:

- Comparar precios, condiciones u horarios en varias webs que no tienen un buscador común.
- Rellenar formularios largos con datos que ya tienes en un documento.
- Recoger información de muchas páginas en una tabla.
- Hacer gestiones en una web hasta el último paso, y dejarte a ti la confirmación.

Las que peor encajan son las que requieren criterio en cada paso, como elegir un regalo, las páginas que
bloquean a los programas automáticos, que piden demostrar que eres una persona, y las que mueven dinero
sin un punto de control.

## Ejemplos

### En el proyecto conductor

Quieres saber qué ediciones de dominio público hay del *Cantar de Heike*, la fuente del
[nue](../../../proyectos/el-bestiario/criaturas/nue.md). Una búsqueda te da enlaces. Un agente de
navegador entra en las bibliotecas digitales, usa el buscador interno de cada una, abre la ficha de cada
edición, mira su licencia y te devuelve una tabla con el título, el año, el traductor y si está en
dominio público. Con la búsqueda, ese trabajo de abrir y mirar fichas te tocaba a ti.

### En el mundo real

Un autónomo tiene que dar de alta a sus cinco clientes nuevos en el portal de facturación electrónica de
su gestoría. Cada alta son tres pantallas de formulario. Le da al agente el documento con los datos de
los clientes y le pide que rellene las altas y se pare antes de guardar cada una. Revisa la última
pantalla de cada alta, confirma y, en veinte minutos, ha terminado lo que le habría llevado una hora.

### Contraejemplo o caso límite

Una persona pide a un agente que le saque entradas para un concierto en cuanto se pongan a la venta. La
web tiene una cola virtual, una comprobación de que el usuario es una persona y un pago con verificación
en el móvil. El agente se queda atascado en la comprobación y no puede pagar sin ella. Las webs diseñadas
para frenar a los programas automáticos también frenan a los agentes, y es intencionado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para tareas repetitivas en páginas web cuyo resultado puedes comprobar, como tablas, formularios o
  comparativas.
- Con un navegador o un perfil separado, sin sesiones que la tarea no necesite.

**Cuándo no:**

- Si una búsqueda o la investigación profunda bastan: son más rápidas y no tocan nada.
- Para pagar o aceptar condiciones sin que lo confirmes tú.
- En webs que prohíben expresamente el acceso automatizado.

## Resumen

- Un agente de navegador abre páginas, hace clic, escribe y navega, no solo lee.
- Ve la página por su estructura, por capturas de pantalla o por ambas.
- Puede trabajar en tu navegador, con tus sesiones, o en uno remoto, separado de tus cuentas.
- Encaja en tareas web repetitivas y comprobables; con tus sesiones abiertas, el riesgo de instrucciones
  escondidas es mayor.

## Siguiente lección

[Los agentes de navegador de hoy](06-los-agentes-de-navegador-de-hoy.md)
