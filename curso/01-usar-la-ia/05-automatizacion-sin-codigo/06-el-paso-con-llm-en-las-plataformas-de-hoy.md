---
id: 01-05-06
titulo: 'El paso con LLM en las plataformas de hoy'
parte: 01
modulo: 05
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-05-05]
volatilidad: volatil
revisado: 2026-12
---

# El paso con LLM en las plataformas de hoy

## Qué vas a aprender

- Cómo se añade un paso con LLM en Make, Zapier, n8n, Power Automate e IFTTT, y en qué planes.
- Qué diferencia hay entre usar la IA incluida en la plataforma y conectar tu propia cuenta de un
  proveedor de modelos.
- Cómo configurar el paso con IA de Make que usarás en la práctica.

## La idea clave

Hay dos formas de poner un LLM en un flujo: usar la IA que la plataforma incluye, que gasta de tu plan,
o conectar tu cuenta en un proveedor de modelos con una clave, que pagas aparte. Hoy, de las cinco
plataformas, solo Make incluye un paso con IA en un plan gratuito que no caduca, sin claves ni cuentas
en otros servicios.

## Explicación

Esta lección es de tipo herramienta: los planes, los modelos y las tarifas cambian cada pocos meses.
Los datos están comprobados en las páginas oficiales de precios y de ayuda en la fecha de `revisado`.
Si algo no coincide con lo que ves, manda la página oficial. Cómo escribir el *prompt* de un paso lo
tienes en la lección [Un paso con LLM](05-un-paso-con-llm.md).

### IA incluida o cuenta propia

- **IA incluida.** La plataforma tiene su propio acuerdo con los proveedores de modelos y te cobra el
  uso en su moneda: créditos, tareas o ejecuciones. No necesitas abrir cuentas en otro sitio. Es lo
  más sencillo para empezar.
- **Cuenta propia.** Abres una cuenta en un proveedor de modelos, generas una **clave de API**, que es
  una contraseña para programas, y la pegas en la plataforma. El proveedor te cobra el uso del modelo
  y la plataforma, sus pasos. Da más control sobre el modelo, pero tienes que vigilar dos facturas y
  guardar bien la clave.
  Cómo se protegen las claves y otras credenciales lo verás en el
  [módulo de seguridad](../../06-construir-aplicaciones/13-seguridad-de-sistemas-de-ia/README.md) de
  la Parte VI.

En los dos casos, el texto que pasa por el paso sale hacia el proveedor del modelo, como viste en la
lección [Plataformas de flujos](03-plataformas-de-flujos.md).

### Cinco plataformas

| Plataforma | Paso con IA | ¿En el plan gratuito? | Cómo se cobra |
| --- | --- | --- | --- |
| Make | Los módulos de Make AI Toolkit, entre ellos *Simple Text Prompt*, con la IA incluida de Make (*Make's AI Provider*) | Sí, en todos los planes. La cuenta propia con clave solo está en los de pago | Créditos según el texto enviado y recibido; cada modelo tiene su tarifa |
| Zapier | Los pasos *AI by Zapier* | No: en el plan gratuito solo puedes probar el resultado, no publicar un flujo con ese paso | Tareas: de 1 a 5 por paso según el nivel del modelo, y más si usa herramientas |
| n8n | Nodos de IA, entre ellos el de agente, con modelos incluidos o con tu clave | Solo durante la prueba de 14 días, con un poco de crédito de IA incluido | Ejecuciones, más créditos de IA si usas los modelos incluidos |
| Power Automate | Las funciones de IA de AI Builder | No: la licencia gratuita no incluye créditos de AI Builder | Créditos de AI Builder, incluidos en los planes Premium |
| IFTTT | Funciones de IA en los *applets*, como resumir o traducir | La página de planes no lo aclara | Créditos de la misma bolsa que las ejecuciones |

### El paso con IA de Make

El módulo *Simple Text Prompt* de Make AI Toolkit envía un *prompt* a un modelo y devuelve su
respuesta, sin claves de API ni cuentas en proveedores. Se configura así:

![Esquema del panel de configuración del módulo Simple Text Prompt de Make, con el selector de modelo arriba, el cuadro del prompt en el centro con un campo del disparador insertado, y a la derecha el panel de campos de los módulos anteriores destacado](img/06-simple-text-prompt-make.svg)

*Esquema de la interfaz de Make, diciembre de 2026*

1. En el escenario, añade un módulo después del disparador y busca **Make AI Toolkit**.
2. Elige **Simple Text Prompt**.
3. Elige el modelo. Para clasificar o extraer, un modelo pequeño basta y gasta menos créditos.
4. Escribe el *prompt*. Donde vaya un dato del flujo, haz clic en el cuadro y elige el campo en el
   panel de campos de los módulos anteriores: queda insertado como una pastilla de color.
5. Ejecuta el escenario una vez y mira la respuesta del módulo.

En el plan gratuito, el uso de la IA tiene además un límite semanal de texto de entrada. Para los
flujos de este módulo, con *prompts* cortos y pocas ejecuciones, sobra.

### Pasos de agente

Algunas plataformas ofrecen ya un **paso de agente**: en lugar de responder a un *prompt*, el paso
decide qué herramientas usar para cumplir un encargo, como los agentes del
[Módulo 4](../04-agentes-desde-el-usuario/01-del-chat-al-agente.md). Make AI Agents, en beta, está en
todos los planes de Make; Zapier Agents tiene un acceso básico en todos los de Zapier; y n8n tiene un
nodo de agente en sus planes en la nube. Un paso de agente rompe lo que hace fiable a un flujo, que
siempre sigue los mismos pasos. Para la práctica no lo necesitas. Cuándo compensa combinar flujos y
agentes lo verás en el
[módulo de multiagente y automatización inteligente](../../06-construir-aplicaciones/12-multiagente-y-automatizacion-inteligente/README.md)
de la Parte VI.

### Ayuda oficial

- [Créditos de Make](https://help.make.com/credits) y
  [Make AI Toolkit](https://apps.make.com/ai-tools).
- [Precios por nivel de modelo de AI by Zapier](https://help.zapier.com/hc/en-us/articles/46425475442829).
- [Créditos de IA de n8n Cloud](https://docs.n8n.io/deploy/use-n8n-cloud/gateway-credits.md).
- [Licencias de Power Automate](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types).
- [Planes de IFTTT](https://ifttt.ai/plans).

## Ejemplos

### En el proyecto conductor

En el escenario de Make, el módulo *Simple Text Prompt* va entre el disparador de la hoja de
respuestas y la acción. En su *prompt*, el de la lección anterior, los huecos `{nombre}`,
`{tradicion}`, `{fuente}` y `{descripcion}` se sustituyen por los campos de las columnas del
formulario, elegidos en el panel de campos. Al ejecutarlo una vez con la propuesta del *nuberu*, la
respuesta del módulo tiene las tres líneas `region`, `decision` y `motivo`.

### En el mundo real

Una consultora que ya paga un proveedor de modelos para su equipo conecta su cuenta a la plataforma
con una clave, en lugar de usar la IA incluida. Así sus datos van al proveedor con el que tiene un
contrato y unas condiciones revisadas, y paga el uso en una sola factura de modelos para toda la
empresa.

### Contraejemplo o caso límite

Un usuario de Zapier gratis añade un paso de *AI by Zapier*, lo prueba y ve una respuesta perfecta.
Al intentar activar el flujo, no puede: su plan solo deja probar ese paso. La prueba funcionó, pero el
flujo nunca habría llegado a ejecutarse solo. Antes de construir, comprueba no solo que el paso existe,
sino que tu plan permite publicarlo.

## Pruébalo

Calcula unos 15 minutos.

1. Abre el escenario de Make que creaste en la lección
   [Las plataformas de flujos de hoy](04-las-plataformas-de-flujos-de-hoy.md).
2. Añade el módulo *Simple Text Prompt* después del disparador y pega el *prompt* que escribiste en la
   lección anterior, con los huecos sustituidos por campos de tu hoja.
3. Ejecuta el escenario una vez y abre la respuesta del módulo.

Resultado esperado: una respuesta por cada fila de la hoja, con exactamente el formato que pediste. Si
no lo cumple, corrige el *prompt* antes de seguir.

## Cuándo sí / cuándo no

**Cuándo sí:**

- La IA incluida, para aprender y para flujos personales de poco volumen.
- La cuenta propia con clave, cuando tu empresa ya tiene un proveedor de modelos con sus condiciones
  revisadas.

**Cuándo no:**

- No uses un paso de agente donde basta un *prompt* con formato fijo.
- No pegues una clave de API en ningún sitio que no sea el campo de la plataforma que la pide, y nunca
  en un *chatbot*.

## Resumen

- El paso con LLM puede usar la IA incluida en la plataforma o tu cuenta en un proveedor de modelos.
- Make incluye pasos con IA en su plan gratuito, sin claves; Zapier y Power Automate, no.
- En Make, el módulo *Simple Text Prompt* recibe el *prompt* con los campos del flujo insertados.
- Los pasos de agente existen, pero un flujo fiable se construye con pasos de formato fijo.

## Siguiente lección

[Cuando el flujo falla](07-cuando-el-flujo-falla.md)
