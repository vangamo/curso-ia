---
id: 01-05-03
titulo: 'Plataformas de flujos'
parte: 01
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-05-02]
volatilidad: estable
revisado: 2026-12
---

# Plataformas de flujos

## Qué vas a aprender

- Qué hace por ti una plataforma de flujos: conectores, cuentas conectadas y ejecuciones.
- Cómo se cobra un flujo y por qué el mismo flujo cuesta distinto en cada plataforma.
- Qué datos salen de tus cuentas cuando las conectas a una plataforma.

## La idea clave

Una plataforma de flujos es un servicio en la nube que vigila tus disparadores y ejecuta tus pasos
mientras tú haces otra cosa. Para hacerlo, se conecta a tus aplicaciones con tu permiso, y cobra por
lo que ejecuta. Antes de elegir una, mira tres cosas: si tiene conectores para tus aplicaciones, cómo
cuenta lo que gastas y qué hace con tus datos.

## Explicación

Podrías escribir un programa que hiciera lo mismo que un flujo, pero tendrías que saber programar,
tenerlo funcionando en un ordenador encendido día y noche y actualizarlo cada vez que una aplicación
cambie. Una plataforma de flujos te ahorra todo eso: tú dibujas el flujo en un editor visual, y ella
lo ejecuta en sus servidores.

### Conectores y cuentas conectadas

Un **[conector](../../glosario.md#c)** es la pieza que permite a la plataforma hablar con una
aplicación concreta: tu correo, tu hoja de cálculo, tu calendario, tu gestor de tareas. Cada conector
ofrece disparadores ("fila nueva", "correo nuevo") y acciones ("añadir fila", "enviar correo").
Cuantos más conectores tenga una plataforma, más aplicaciones puedes unir sin trucos.

Para usar un conector, la plataforma te pide que **conectes tu cuenta**: inicias sesión en la
aplicación y le das permiso para leer o escribir en tu nombre. Desde ese momento, la plataforma puede
hacer en esa aplicación lo que hayas autorizado, aunque tú no estés delante. Algunos servicios ponen
trabas a las plataformas: por ejemplo, conectar el correo de una cuenta personal puede exigir pasos
técnicos que una cuenta de empresa no pide.

### Ejecuciones e historial

Cada vez que el disparador salta y el flujo recorre sus pasos, se produce una
**[ejecución](../../glosario.md#e)**. La plataforma guarda un registro de cada una: cuándo empezó, qué
datos recibió cada paso, qué devolvió y si terminó bien o con error. Ese **historial de ejecuciones**
es tu principal herramienta para saber si el flujo funciona, y lo usarás a fondo en la lección
[Cuando el flujo falla](07-cuando-el-flujo-falla.md). En los planes gratuitos, el historial se guarda
pocos días.

### Cómo se cobra

Todas las plataformas tienen límites, también en sus planes gratuitos, pero no los cuentan igual:

- **Por paso o por operación:** cada paso que se ejecuta cuenta. Un flujo de cinco pasos gasta cinco
  veces más que uno de un paso.
- **Por ejecución:** cada vez que el flujo se pone en marcha cuenta una, tenga los pasos que tenga.
- **Por créditos:** una unidad común en la que cada tipo de paso gasta una cantidad distinta. Los
  pasos con IA suelen gastar más, según el texto que envían y reciben.

Por eso el mismo flujo puede caber de sobra en el plan gratuito de una plataforma y agotar el de otra
en pocos días. Además del gasto, los planes gratuitos suelen limitar:

- cuántos flujos puedes tener activos a la vez;
- cada cuánto se comprueba un disparador;
- cuántos pasos puede tener un flujo;
- qué conectores puedes usar.

Calcula antes de construir: cuántas veces al mes saltará el disparador y cuántos pasos tendrá el flujo.

### Qué datos salen de tus cuentas

Cuando conectas una cuenta, los datos que pasan por el flujo salen de esa aplicación hacia la
plataforma, y, si hay un paso con IA, también hacia el proveedor del modelo. Un flujo que lee tus
correos manda el texto de esos correos a dos empresas más. Tres reglas prácticas:

- Da solo los permisos que el flujo necesita. Si solo lee una hoja, no le des acceso a todo tu
  almacenamiento.
- Empieza con datos de prueba o que no sean sensibles.
- Antes de conectar cuentas de tu trabajo, comprueba qué permite tu empresa.

Qué información no conviene compartir con un servicio de IA y cómo leer sus condiciones lo verás en el
[Módulo 6](../06-uso-responsable/01-que-no-compartir-con-un-asistente.md).

## Ejemplos

### En el proyecto conductor

El flujo de propuestas de criatura necesita dos conectores: el de la hoja de cálculo, para el
disparador y la acción, y el del modelo de lenguaje, para el paso de IA. Si llegan 30 propuestas al
mes y el flujo tiene tres pasos, en una plataforma que cobra por paso gasta 90 unidades; en una que
cobra por ejecución, 30. Los únicos datos que salen son las propuestas, que no son personales, así que
es un buen flujo para aprender.

### En el mundo real

Un fisioterapeuta autónomo quiere que cada cita nueva de su agenda en línea cree un recordatorio en su
móvil. Encuentra dos plataformas con conectores para su agenda. Una lo cobra por paso y la otra por
ejecución. Con 200 citas al mes y dos pasos, la primera se sale del plan gratuito y la segunda no. La
elección no depende de cuál es "mejor", sino de cómo encaja su flujo en cada forma de cobrar.

### Contraejemplo o caso límite

Una empleada conecta su correo de trabajo a una plataforma con su cuenta personal para clasificar las
consultas de clientes. Funciona, pero acaba de enviar los datos de los clientes a dos empresas que su
organización no ha aprobado. El flujo no tenía ningún error técnico: el error fue conectar la cuenta.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para unir aplicaciones que ya usas y que la plataforma tiene en su lista de conectores.
- Cuando el volumen de tu flujo cabe en el plan, contado como lo cuenta esa plataforma.

**Cuándo no:**

- Si la tarea vive dentro de un solo *chatbot* y se repite a una hora: te basta una
  [tarea programada](../02-chatbots-y-asistentes/19-tareas-programadas.md).
- Si el flujo tendría que leer datos que tu empresa no permite sacar de sus sistemas.

## Resumen

- Una plataforma de flujos ejecuta tus flujos en la nube, con conectores a tus aplicaciones.
- Conectar una cuenta le da permiso para actuar en tu nombre en esa aplicación.
- Cada ejecución queda en un historial que sirve para comprobar el flujo.
- Las plataformas cobran por paso, por ejecución o por créditos: calcula el gasto antes de construir.
- Los datos del flujo salen hacia la plataforma y hacia el proveedor del modelo.

## Siguiente lección

[Las plataformas de flujos de hoy](04-las-plataformas-de-flujos-de-hoy.md)
