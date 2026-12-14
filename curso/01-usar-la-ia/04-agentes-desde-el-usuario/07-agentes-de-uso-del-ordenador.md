---
id: 01-04-07
titulo: 'Agentes de uso del ordenador'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-05]
volatilidad: estable
revisado: 2026-12
---

# Agentes de uso del ordenador

## Qué vas a aprender

- Qué es un agente de uso del ordenador y qué añade a un agente de navegador.
- La diferencia entre un agente que trabaja en un ordenador virtual y uno que usa el tuyo.
- Por qué el modo agente de los *chatbots* es el caso más común, y cuándo te conviene.

## La idea clave

Un **[agente de uso del ordenador](../../glosario.md#a)** no se limita a la web: trabaja con un
ordenador completo, con archivos, programas y pantalla. Puede ver la pantalla y mover el ratón y el
teclado, o usar directamente los archivos y los programas. El caso más común hoy es el modo agente de los
*chatbots*, que trabaja en un ordenador virtual en la nube y te entrega un resultado terminado, como un
documento o una hoja de cálculo.

## Explicación

### Más allá del navegador

Un [agente de navegador](05-agentes-de-navegador.md) solo maneja páginas web. Muchas tareas necesitan
más: descargar un archivo, abrirlo con una hoja de cálculo, hacer unas cuentas, crear una gráfica y
guardar una presentación. Un agente de uso del ordenador tiene herramientas para todo eso en su
[bucle interno](02-el-bucle-interno-observar-razonar-actuar.md):

- **Navegar**, como el agente de navegador.
- **Manejar archivos**: crear, leer, mover y guardar documentos en una carpeta.
- **Ejecutar programas**, a menudo pequeños programas que escribe él mismo para calcular o convertir
  formatos.
- **Usar la pantalla**: mirar una captura, mover el ratón, hacer clic y escribir, en cualquier
  aplicación, incluso en las que no tienen otra forma de controlarse.

La última herramienta es la más general y la más lenta. Un agente que tiene que hacer clic en un menú
mirando capturas da muchos más pasos que uno que puede abrir el archivo directamente. Por eso los
productos usan la pantalla como último recurso: primero prueban las herramientas directas, después el
navegador y, solo si no hay otra forma, la pantalla.

### Un ordenador virtual o el tuyo

Igual que con el navegador, hay dos sitios donde puede trabajar el agente:

| | Ordenador virtual en la nube | Tu ordenador |
| --- | --- | --- |
| Qué es | Un ordenador temporal del proveedor, vacío, que el agente usa solo para tu tarea | Tu propio equipo, con tus archivos y tus programas |
| Cómo le das el material | Subes los archivos o le das enlaces | Le das permiso para una carpeta o una aplicación concreta |
| Cuándo trabaja | Aunque apagues tu equipo | Con tu equipo encendido y la aplicación abierta |
| Riesgo | Bajo: no toca nada tuyo que no le hayas dado | Mayor: puede tocar lo que le permitas, y a veces sin separación entre el agente y tus programas |

El ordenador virtual es la opción segura y la más habitual. El tuyo es útil cuando la tarea necesita un
programa que solo tienes tú o archivos que no quieres subir, pero exige ser muy preciso con los
permisos de [Autonomía y control](04-autonomia-y-control.md): una carpeta concreta, no el disco entero;
una aplicación concreta, no todas.

### El modo agente de los *chatbots*

Los principales *chatbots* tienen un modo, con nombres distintos en cada producto, que convierte la
conversación en un encargo. Cuando lo eliges, el *chatbot* deja de contestar con un mensaje y empieza a
trabajar en un ordenador virtual: busca, navega, descarga, escribe programas, crea archivos y te entrega
el resultado. A menudo te enseña el plan, la lista de acciones y, a veces, la pantalla del ordenador
virtual en directo.

Es el agente de uso del ordenador más fácil de usar, porque no instalas nada y empiezas desde el mismo
sitio donde ya chateas. Sus resultados típicos son documentos terminados: un informe con tablas, una hoja
de cálculo con fórmulas, una presentación o una pequeña web.

La [investigación profunda](../02-chatbots-y-asistentes/11-investigacion-profunda.md) del Módulo 2 es un
caso especial de este modo, limitado a buscar, leer y escribir un informe. El modo agente hace lo mismo y
además actúa.

### Lo que cuesta

Un agente de uso del ordenador es la forma más cara de usar un modelo: cada vuelta del bucle interno es
una llamada al modelo, a menudo con una imagen de la pantalla, y una tarea puede tener cientos de vueltas.
Por eso los productos lo limitan más que el chat, con cuotas, créditos o un número de tareas al mes.
Antes de lanzarlo, piensa si la tarea lo necesita o si un chat con un archivo adjunto basta.

## Ejemplos

### En el proyecto conductor

Pides al modo agente de un *chatbot*: "Con las 22 fichas de criatura que te adjunto, crea una hoja de
cálculo con una fila por criatura y una columna por cada campo de la ficha, y añade una gráfica del
nivel de desafío por región". El agente lee las fichas en su ordenador virtual, escribe un pequeño
programa para pasarlas a una tabla, crea la hoja y la gráfica, comprueba que hay 22 filas y te entrega el
archivo. Es, en pequeño, lo que harás con código en la [Parte III](../../03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo.md).

### En el mundo real

Un técnico de recursos humanos recibe cada mes un informe de fichajes en un programa antiguo que solo
funciona en su ordenador y no se puede exportar. Con un agente que usa su ordenador, limitado a ese
programa y a una carpeta, el agente abre el programa, navega por los menús mirando la pantalla, copia los
datos de cada empleado y los pasa a una hoja de cálculo. Es lento, pero le ahorra una mañana de copiar a
mano.

### Contraejemplo o caso límite

Alguien lanza el modo agente para resumir un PDF de diez páginas. El agente arranca su ordenador virtual,
abre el archivo, escribe un programa para extraer el texto y entrega el resumen en tres minutos,
gastando una parte de su cuota mensual. Adjuntar el PDF a una conversación normal habría dado el mismo
resumen en segundos. El [análisis de archivos](../02-chatbots-y-asistentes/09-analisis-de-archivos.md)
del Módulo 2 basta para eso.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para tareas que combinan web, archivos y programas y acaban en un documento terminado.
- Con un ordenador virtual cuando no hace falta nada de tu equipo.
- Con tu ordenador, solo si la tarea necesita un programa o unos archivos que no pueden salir de él, y
  con permisos para esa aplicación o esa carpeta.

**Cuándo no:**

- Si un chat con archivos adjuntos, la búsqueda o la investigación profunda bastan.
- Para trabajar en tu ordenador con permisos amplios o en programas donde un error es grave, como la
  banca.

## Resumen

- Un agente de uso del ordenador maneja archivos, programas y pantalla, no solo la web.
- Puede trabajar en un ordenador virtual, separado de lo tuyo, o en tu ordenador, con permisos
  concretos.
- El modo agente de los *chatbots* es el caso más común y entrega documentos terminados.
- Es la forma más cara de usar un modelo: los productos lo limitan con cuotas o créditos.

## Siguiente lección

[Los agentes de uso del ordenador de hoy](08-los-agentes-de-uso-del-ordenador-de-hoy.md)
