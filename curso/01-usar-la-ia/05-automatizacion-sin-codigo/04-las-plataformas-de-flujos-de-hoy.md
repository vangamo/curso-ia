---
id: 01-05-04
titulo: 'Las plataformas de flujos de hoy'
parte: 01
modulo: 05
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-05-03]
volatilidad: volatil
revisado: 2026-12
---

# Las plataformas de flujos de hoy

## Qué vas a aprender

- Qué ofrecen hoy Make, Zapier, n8n, Power Automate e IFTTT en sus planes gratuitos.
- Cómo llama cada plataforma al flujo y a sus pasos, para no perderte en su ayuda.
- Qué plataforma usarás en la práctica del módulo y por qué.

## La idea clave

Las cinco plataformas hacen lo mismo con nombres distintos, pero sus planes gratuitos son muy
diferentes. Para la práctica de este módulo usarás Make: su plan gratuito admite un flujo con un
disparador, un paso con IA y una acción, sin instalar nada y sin pagar.

## Explicación

Esta lección es de tipo herramienta: los planes, los precios y los límites cambian cada pocos meses.
Los datos están comprobados en las páginas oficiales de precios y de ayuda en la fecha de `revisado`.
Si algo no coincide con lo que ves, manda la página oficial. Qué son los conectores, las ejecuciones y
las formas de cobrar lo tienes en la lección [Plataformas de flujos](03-plataformas-de-flujos.md).

### Cinco plataformas

| Plataforma | Dónde se usa | Plan gratuito | Cómo cobra | Primer plan de pago |
| --- | --- | --- | --- | --- |
| Make (República Checa, hoy parte de Celonis) | Web | 1.000 créditos al mes, 2 flujos activos, disparadores comprobados cada 15 minutos como mínimo, historial de 7 días | Créditos: la mayoría de pasos gasta 1; los pasos con IA, según el texto | Core, desde 9 dólares al mes |
| Zapier (Estados Unidos) | Web | 100 tareas al mes, flujos de solo dos pasos (disparador y una acción), disparadores comprobados cada 15 minutos | Tareas: cada paso que se ejecuta | Professional, desde 19,99 dólares al mes con pago anual; prueba gratuita de 14 días |
| n8n (Alemania) | Web, o instalada en un servidor propio | Sin plan gratuito en la nube: prueba de 14 días con 1.000 ejecuciones. La versión para instalar en un servidor propio no tiene ese límite, pero exige conocimientos técnicos | Ejecuciones: cada vez que el flujo se pone en marcha, tenga los pasos que tenga | Starter, desde 20 euros al mes con pago anual |
| Power Automate (Microsoft, Estados Unidos) | Web y, en Windows, escritorio | Licencia gratuita, también con cuentas personales: flujos en la nube con conectores estándar, sin compartirlos, hasta 6.000 acciones al día | Por licencia de usuario; los conectores *premium* y la IA, en planes de pago | Premium, desde 15 dólares por usuario al mes con pago anual |
| IFTTT (Estados Unidos) | Web y móvil | 1.000 créditos al mes y flujos ilimitados | Créditos: cada ejecución y cada función de IA gastan de la misma bolsa | Starter, desde 4,99 dólares al mes |

Los *chatbots* también empiezan a automatizar: como viste en
[Las tareas programadas en los chatbots de hoy](../02-chatbots-y-asistentes/20-las-tareas-programadas-en-los-chatbots-de-hoy.md),
ChatGPT permite en sus planes de pago tareas que se disparan con un correo o un mensaje. Para un caso
sencillo dentro de un *chatbot* puede bastar; para unir varias aplicaciones con pasos fijos, una
plataforma de flujos da más control.

### Cada una lo llama a su manera

| Plataforma | El flujo | Un paso |
| --- | --- | --- |
| Make | Escenario (*scenario*) | Módulo (*module*) |
| Zapier | *Zap* | Paso (*step*) |
| n8n | Flujo de trabajo (*workflow*) | Nodo (*node*) |
| Power Automate | Flujo de nube (*cloud flow*) | Acción (*action*) |
| IFTTT | *Applet* | Disparador y acción |

### La plataforma de la práctica: Make

La práctica necesita un disparador, un paso con IA y una acción, todo en un plan gratuito y sin
instalar nada:

- **Zapier** no lo permite gratis: su plan gratuito solo admite flujos de dos pasos y no deja publicar
  un paso de IA.
- **n8n** solo es gratuito durante la prueba, o instalado en un servidor propio, que queda fuera de un
  módulo sin código.
- **Power Automate** gratis no incluye créditos para su IA.
- **IFTTT** ofrece IA en sus flujos, pero su página de planes no aclara qué funciones de IA entran en
  el gratuito.
- **Make** sí: su plan gratuito incluye pasos de IA sin cuenta en un proveedor de modelos, como verás
  en la lección [El paso con LLM en las plataformas de hoy](06-el-paso-con-llm-en-las-plataformas-de-hoy.md).

Make también tiene una ventaja de vocabulario: sus escenarios se dibujan como módulos unidos por
líneas, y eso se parece mucho al esquema de la lección
[Disparadores, pasos y acciones](02-disparadores-pasos-y-acciones.md).

![Esquema del editor de escenarios de Make con tres módulos unidos por líneas de izquierda a derecha, el primero marcado como disparador, y abajo la barra con el botón para ejecutar una vez y el interruptor de programación destacado](img/04-escenario-make.svg)

*Esquema de la interfaz de Make, diciembre de 2026*

En el editor, cada círculo es un módulo. El primero es el disparador. Abajo hay un botón para
ejecutar el escenario una vez, con el que lo pruebas, y el interruptor que lo deja activo según la
programación que elijas.

### Ayuda oficial

- [Precios de Make](https://www.make.com/en/pricing) y [créditos de Make](https://help.make.com/credits).
- [Precios de Zapier](https://zapier.com/pricing).
- [Precios de n8n](https://n8n.io/pricing) y
  [prueba gratuita de n8n Cloud](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial.md).
- [Licencias de Power Automate](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types).
- [Planes de IFTTT](https://ifttt.ai/plans).

## Ejemplos

### En el proyecto conductor

El flujo de propuestas de criatura tiene tres pasos: el disparador, el paso con IA y la acción. En
Zapier gratis no cabe, porque solo admite dos. En Make gasta unos pocos créditos por propuesta: la
lectura de la fila, la llamada al modelo según el texto, y la fila nueva. Con unas decenas de propuestas
al mes, queda muy lejos de los 1.000 créditos.

### En el mundo real

Una pequeña empresa que ya trabaja con Microsoft 365 automatiza la recepción de pedidos con Power
Automate: los conectores de Outlook y Excel ya están en su licencia y no tiene que conectar sus datos a
otra empresa. Una diseñadora autónoma que usa herramientas de varios proveedores elige Make, porque
encuentra conectores para todas.

### Contraejemplo o caso límite

Un estudiante monta su flujo en la prueba gratuita de n8n porque le gusta su editor. A los 14 días la
prueba termina y el flujo se detiene. No es un error de la plataforma: una prueba no es un plan
gratuito. Antes de construir algo que quieres dejar funcionando, comprueba si el plan dura.

## Pruébalo

Calcula unos 15 minutos.

1. Crea una cuenta gratuita en Make. No te pedirá tarjeta.
2. Crea un escenario nuevo y añade como primer módulo el de Google Sheets que vigila filas nuevas
   (*Watch New Rows*). Conecta tu cuenta de Google cuando te lo pida y elige una hoja de prueba con una
   fila de encabezados y dos filas de datos.
3. Pulsa el botón de ejecutar una vez y mira qué datos ha traído el disparador.

Resultado esperado: ves los campos de tus filas, con el nombre de cada columna. Son los datos que
podrán usar los pasos siguientes.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Make, para aprender y para flujos personales con pasos de IA en el plan gratuito.
- Power Automate, si tu trabajo ya está en Microsoft 365.
- Zapier, si necesitas un conector que solo tiene él y tu flujo cabe en dos pasos o pagas un plan.
- n8n, si tu empresa quiere los flujos en sus propios servidores y tiene a alguien técnico.

**Cuándo no:**

- No construyas un flujo que quieres mantener sobre una prueba gratuita.
- No elijas por la marca: elige por los conectores que necesitas y por cómo cobra tu volumen.

## Resumen

- Make, Zapier, n8n, Power Automate e IFTTT hacen lo mismo con nombres distintos.
- Sus planes gratuitos cambian mucho: pasos permitidos, flujos activos, IA incluida y forma de cobrar.
- Zapier gratis solo admite dos pasos; n8n en la nube solo tiene una prueba.
- La práctica usa Make, porque su plan gratuito admite un disparador, un paso con IA y una acción.

## Siguiente lección

[Un paso con LLM](05-un-paso-con-llm.md)
