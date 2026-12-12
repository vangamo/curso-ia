---
id: 01-04-09
titulo: 'Agentes de código'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-02, 01-04-04]
volatilidad: estable
revisado: 2026-12
---

# Agentes de código

## Qué vas a aprender

- Qué hace un agente de código y en qué se diferencia de pedir código en un chat.
- Cómo puede usarlo alguien que no programa: describir, probar y pedir cambios.
- Qué comprobar antes de usar o compartir lo que ha construido.

## La idea clave

Un **[agente de código](../../glosario.md#a)** escribe un programa, lo ejecuta, lee los errores y lo
corrige hasta que funciona. No necesitas leer el código para usarlo: describes lo que quieres, pruebas
el resultado como lo probaría cualquier usuario y pides cambios. Lo que sí necesitas es saber qué
comprobar, porque "funciona" y "hace lo que querías" no son lo mismo.

## Explicación

### Del código en un chat al agente de código

Si pides a un *chatbot* "hazme una calculadora de presupuestos", te devuelve un bloque de código. Si no
programas, ahí empiezan los problemas: dónde lo pegas, cómo lo ejecutas, qué haces con el error que
aparece. Cada error te obliga a volver al chat, copiarlo y pegar la corrección.

Un agente de código hace ese ir y venir por ti. Su
[bucle interno](02-el-bucle-interno-observar-razonar-actuar.md) tiene herramientas para escribir
archivos, ejecutar programas y leer lo que sale:

1. Escribe el código.
2. Lo ejecuta en un entorno propio, normalmente un ordenador aislado.
3. Observa el resultado: un error, una prueba que falla o una página que no se ve bien.
4. Razona qué falla, cambia el código y vuelve a ejecutarlo.

Y su [bucle externo](03-el-bucle-externo-planificar-revisar-repetir.md) planifica el programa por
partes y comprueba, al final, que cumple lo que pediste. Para él, un mensaje de error es información, no
un obstáculo: lo lee y actúa.

### Qué puedes construir sin programar

Un agente de código es útil para quien no programa cuando el resultado es algo que se puede probar
usándolo:

- **Pequeñas herramientas web:** una calculadora, un formulario que guarda respuestas, un buscador sobre
  una lista.
- **Conversiones y limpiezas de datos:** pasar cien archivos de un formato a otro, unir hojas de cálculo,
  renombrar documentos con una regla.
- **Páginas sencillas:** la web de una asociación, una página de presentación, un catálogo.
- **Prototipos:** una primera versión para enseñar una idea antes de encargarla a un equipo técnico.

Lo que no encaja sin conocimientos técnicos son los programas que van a manejar datos personales,
dinero o muchos usuarios, porque ahí los fallos no se ven al usarlos: seguridad, privacidad,
rendimiento. Ese trabajo necesita a alguien que lea el código. Lo aprenderás a partir de la
[Parte II](../../02-bases-tecnicas/README.md).

### Tu papel: describir, probar, pedir

Sin leer el código, tu trabajo se parece al de quien encarga una obra:

- **Describir.** Qué debe hacer, para quién y con qué datos. Incluye ejemplos concretos: "si escribo 3
  horas a 40 euros, debe salir 120 euros más IVA".
- **Probar.** Usa el resultado con casos normales y con casos raros: un campo vacío, un número negativo,
  un nombre con tilde. Los agentes suelen probar el caso normal y olvidar los raros.
- **Pedir cambios uno a uno.** "Cuando el campo está vacío, la página se queda en blanco; muestra un
  mensaje". Un cambio por mensaje, como en el ciclo de mejora del
  [Módulo 3](../03-prompting-de-usuario/06-iterar-sobre-las-respuestas.md).

### Dónde trabaja y qué controlar

Los agentes de código trabajan en tres tipos de sitio:

- **Una web que construye aplicaciones**: describes la aplicación y la ves funcionando en la misma
  página. Es la forma más fácil para quien no programa.
- **Un ordenador en la nube** que trabaja sobre un proyecto guardado en internet y te entrega los
  cambios para que los revises.
- **Tu ordenador**, en una aplicación, en el terminal o en el editor de código. Es la forma habitual de
  los programadores.

En tu ordenador, el agente puede ejecutar órdenes que borran o cambian archivos. Por eso estos productos
piden aprobación antes de las órdenes sensibles, y conviene mantenerla: lo que viste en
[Autonomía y control](04-autonomia-y-control.md) vale igual aquí. Y una regla más: si la herramienta
necesita una contraseña o una clave de un servicio, no la escribas en el chat ni la pegues en el código.
Pregunta al agente cómo guardarla de forma segura, o pide ayuda a alguien técnico.

## Ejemplos

### En el proyecto conductor

Pides a un agente de código: "Crea una página web con un buscador de las criaturas de *El Bestiario*. Al
escribir parte del nombre, debe mostrar las criaturas que coinciden con su región y su nivel de desafío.
Usa los datos de estas fichas". Adjuntas varias fichas. El agente escribe la página, la ejecuta, ve que
los nombres con tilde, como el del
[ojáncanu](../../../proyectos/el-bestiario/criaturas/ojancanu.md), no aparecen al buscar "ojancanu", y lo
corrige. Tú pruebas a buscar "kap", "ZMEY" y una criatura que no existe, y pides que en ese caso diga
"Ninguna criatura coincide".

### En el mundo real

La secretaria de una asociación de vecinos necesita un formulario de inscripción para la fiesta del
barrio que calcule el precio según el número de adultos y de niños. Con un agente de código que
construye aplicaciones en la web, lo tiene funcionando en una tarde. Lo prueba con familias de distintos
tamaños antes de compartir el enlace, y descubre que el descuento para familias numerosas se aplicaba dos
veces.

### Contraejemplo o caso límite

Un pequeño comercio pide a un agente de código una tienda en línea completa, con pagos y cuentas de
clientes, y la publica el mismo día porque "funciona". Funciona al comprar, pero las contraseñas de los
clientes se guardan sin protección. Nada de eso se ve al usar la tienda. Para programas que manejan
datos personales o pagos, un agente de código es un buen punto de partida, pero no sustituye la revisión
de alguien que sepa leer el código.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para herramientas pequeñas, conversiones de datos, páginas sencillas y prototipos que puedes probar
  usándolos.
- Cuando puedes describir con ejemplos cuál es el resultado correcto.

**Cuándo no:**

- Para programas con datos personales, pagos o muchos usuarios, sin una revisión técnica.
- En tu ordenador con la aprobación de órdenes desactivada.

## Resumen

- Un agente de código escribe, ejecuta y corrige programas en un bucle, hasta que funcionan.
- Quien no programa puede usarlo describiendo con ejemplos, probando y pidiendo cambios de uno en uno.
- Trabaja en webs que construyen aplicaciones, en un ordenador en la nube o en tu ordenador.
- "Funciona" no es "es seguro": lo que maneja datos personales o dinero necesita una revisión técnica.

## Siguiente lección

[Los agentes de código de hoy](10-los-agentes-de-codigo-de-hoy.md)
