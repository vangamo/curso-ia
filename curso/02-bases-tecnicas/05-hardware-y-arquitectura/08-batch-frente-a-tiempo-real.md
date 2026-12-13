---
id: 02-05-08
titulo: "Batch frente a tiempo real"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-03, 02-01-14]
volatilidad: estable
revisado: 2026-12
---

# Batch frente a tiempo real

## Qué vas a aprender

- La diferencia entre latencia y rendimiento, y por qué no se pueden maximizar a la vez.
- Cuándo un trabajo de IA puede esperar y procesarse por lotes, y cuándo necesita respuesta inmediata.
- Qué son las API por lotes de los proveedores y por qué son más baratas.

## La idea clave

Hay trabajos que alguien está esperando, como la respuesta de un chatbot, y trabajos que pueden esperar,
como resumir los 10.000 correos de ayer. Los primeros se procesan **en tiempo real**: importa que cada
respuesta llegue pronto. Los segundos se procesan **por lotes**: importa hacer mucho trabajo por euro, no
cuándo termina cada pieza. Agrupar trabajo aprovecha mucho mejor el hardware, y por eso los proveedores
cobran bastante menos por las peticiones que aceptan esperar.

## Explicación

### Latencia y rendimiento

Dos medidas describen lo rápido que va un sistema, y no son la misma:

- La **[latencia](../../glosario.md#l)** es cuánto tarda en llegar una respuesta desde que la pides. En
  un LLM se suele separar en dos: lo que tarda en llegar el primer *token* y lo que tarda la respuesta
  entera.
- El **rendimiento** (*throughput*) es cuánto trabajo hace el sistema por unidad de tiempo: peticiones
  por minuto o *tokens* por segundo, contando todos los usuarios juntos.

Un restaurante lo ilustra bien. Si el cocinero prepara cada plato en cuanto llega el pedido, cada cliente
espera poco: baja latencia. Si espera a tener diez pedidos del mismo plato y los cocina juntos, saca más
platos por hora, pero el primer cliente espera más: más rendimiento, más latencia.

### Por qué agrupar aprovecha el hardware

En la lección [Memoria y VRAM](03-memoria-y-vram.md) viste que generar un *token* obliga a leer todos los
pesos del modelo. Si el servidor atiende una sola conversación, lee los pesos para generar un *token*.
Si atiende 32 conversaciones a la vez, lee los pesos **una vez** y genera un *token* para cada una de
las 32. El cálculo crece, pero la lectura de memoria, que era el cuello de botella, se reparte.

Por eso los servidores de los proveedores agrupan las peticiones de muchos usuarios. Los motores de
inferencia para servidores, como vLLM, van metiendo peticiones nuevas en el grupo a medida que otras
terminan. Cuanto más grande es el grupo, más *tokens* por segundo en total, pero cada usuario recibe los
suyos algo más despacio.

### Tiempo real

Un trabajo es de **tiempo real** cuando una persona, u otro programa, espera la respuesta para seguir. Un
chatbot, un asistente de código o el bucle agéntico que programaste en el Módulo 1 son de tiempo real:
cada segundo de espera se nota.

En tiempo real se paga por la latencia baja: el proveedor tiene que tener hardware listo en todo momento,
incluso en las horas de poco uso, y no puede esperar a llenar los grupos. Por eso las respuestas se
envían en *streaming*, *token* a *token*: la latencia hasta el primer *token* es lo que más nota quien
espera.

### Por lotes

Un trabajo es de **[procesamiento por lotes](../../glosario.md#p)** (*batch*) cuando nadie espera cada
resultado: lo importante es que el conjunto esté listo a tiempo, por ejemplo mañana por la mañana.
Clasificar las incidencias del día, generar descripciones para todo un catálogo o evaluar un modelo con
mil preguntas son trabajos por lotes.

Los grandes proveedores de LLM ofrecen **API por lotes**: envías un fichero con miles de peticiones, el
proveedor las procesa cuando le viene bien, con un plazo máximo que suele ser de un día, y te devuelve un
fichero con las respuestas. A cambio de no tener prisa, cada petición cuesta bastante menos, a menudo la
mitad. El proveedor llena con ellas los huecos de su hardware.

### Cómo decidir

| Pregunta | Tiempo real | Por lotes |
| --- | --- | --- |
| ¿Alguien espera cada respuesta? | Sí | No |
| ¿Qué importa medir? | Latencia | Rendimiento y coste |
| ¿Cómo se pide? | Una petición, una respuesta | Muchas peticiones juntas |
| ¿Coste por petición? | El normal | Bastante menor con una API por lotes |

Muchos sistemas tienen las dos partes. Una tienda online responde en tiempo real a la pregunta de un
cliente, y por la noche, por lotes, actualiza las descripciones de todos los productos.

Cómo optimizar la latencia y el coste de un sistema en producción se ve en la Parte VII, en el módulo
[Rendimiento y coste](../../07-produccion-negocio/04-rendimiento-y-coste/README.md).

## Ejemplos

### En el proyecto conductor

*El Bestiario* tiene dos usos del LLM muy distintos. El agente del Módulo 1, que responde preguntas sobre
el canon mientras juegas, es de tiempo real: quieres la respuesta ya. En cambio, generar una descripción
breve para cada una de las criaturas de las siete regiones de Confluencia puede hacerse por lotes: lo
lanzas, y mañana tienes todas. Con el modelo local del Módulo 4, que tardaba más de un minuto en responder
con herramientas, el agente es lento para jugar, pero el trabajo por lotes le va bien: no importa que
tarde, mientras termine.

### En el mundo real

El servicio de atención al cliente de una compañía eléctrica recibe 20.000 correos al día. El asistente
que sugiere respuestas a los agentes mientras atienden una llamada va en tiempo real. La clasificación de
todos los correos del día por tema, para el informe de la mañana siguiente, se envía cada noche a la API
por lotes del proveedor, y cuesta la mitad.

### Contraejemplo o caso límite

Por lotes no significa "barato siempre". Si un trabajo por lotes falla a medias y no lo detectas hasta el
día siguiente, has perdido un día. Y si alguien empieza a necesitar los resultados al momento, por ejemplo
para avisar de una incidencia grave en cuanto llega el correo, el lote ya no sirve: esa parte tiene que
pasar a tiempo real.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa una API por lotes para trabajos grandes que pueden esperar horas: clasificar, resumir o evaluar.
- Usa tiempo real, con *streaming*, cuando una persona espera la respuesta.

**Cuándo no:**

- No uses una API por lotes cuando alguien necesita el resultado en minutos.
- No pagues por tiempo real un trabajo que nadie mira hasta el día siguiente.

## Resumen

- La latencia es lo que tarda una respuesta; el rendimiento, el trabajo total por unidad de tiempo.
- Agrupar peticiones aprovecha el hardware, porque los pesos se leen una vez para todas.
- Tiempo real cuando alguien espera la respuesta; por lotes cuando importa el conjunto.
- Las API por lotes de los proveedores procesan muchas peticiones en un plazo de horas y cuestan bastante
  menos.
- Muchos sistemas combinan las dos formas.

## Siguiente lección

[Colas y workers](09-colas-y-workers.md)
