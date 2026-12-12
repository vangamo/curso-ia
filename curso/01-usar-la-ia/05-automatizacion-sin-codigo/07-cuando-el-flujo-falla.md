---
id: 01-05-07
titulo: 'Cuando el flujo falla'
parte: 01
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-05-03, 01-05-05]
volatilidad: estable
revisado: 2026-12
---

# Cuando el flujo falla

## Qué vas a aprender

- Cuáles son los cuatro fallos más habituales de un flujo y cómo se reconocen.
- Cómo usar el historial de ejecuciones para encontrar en qué paso falló.
- Qué hacer en cada caso: avisos, reintentos, una ruta alternativa o pasar el caso a una persona.

## La idea clave

Un flujo fallará, y a menudo sin que te enteres, porque nadie lo está mirando. Diseña desde el
principio qué pasa cuando algo sale mal: que la plataforma te avise, que reintente los fallos
pasajeros y que los casos dudosos vayan por una ruta que acaba en una persona, no en una acción.

## Explicación

Cuando haces una tarea a mano, notas enseguida si algo no cuadra. Un flujo no nota nada: si recibe
datos raros, hace con ellos lo mismo que con los buenos, o se detiene en silencio. Por eso un flujo
que funciona el primer día no es un flujo terminado. Lo que lo hace fiable es lo que ocurre en los días
malos.

### Cuatro fallos habituales

1. **El disparador no salta.** No ves ninguna ejecución, aunque esperabas alguna. Causas típicas: el
   flujo no está activado, vigila otra hoja o carpeta, la conexión con tu cuenta ha caducado o los datos
   nuevos no están donde el disparador mira. Por ejemplo, algunos disparadores de hojas de cálculo
   solo ven las filas añadidas al final, no las que alguien inserta en medio.
2. **Una aplicación conectada falla.** La ejecución se detiene en un paso con un mensaje de error. Si
   es pasajero (el servicio estaba caído un momento), un reintento lo resuelve. Si no (has borrado la
   hoja, has quitado un permiso), se repetirá en cada ejecución hasta que lo arregles.
3. **El paso con LLM responde mal.** Es el más traicionero, porque la ejecución termina "bien". Puede
   pasar de dos formas:
   - la respuesta no tiene el formato pedido, y el paso siguiente no sabe qué hacer con ella;
   - el formato es correcto, pero la decisión es equivocada.
4. **Se agota el límite del plan.** El flujo se detiene hasta el mes siguiente o hasta que amplíes el
   plan. Pasa cuando un disparador salta mucho más de lo previsto, por ejemplo con un correo que llega
   cien veces o un flujo que escribe en la misma hoja que vigila.

### El historial de ejecuciones

Para cualquiera de los cuatro, empieza por el historial que viste en la lección
[Plataformas de flujos](03-plataformas-de-flujos.md). Abre la ejecución que falló y recórrela paso a
paso: qué datos entraron en cada uno y qué salió. El primer paso cuya salida no es la que esperabas es
donde está el problema. Si no hay ninguna ejecución, el problema está en el disparador.

Mira el historial a menudo la primera semana, aunque todo parezca ir bien. El fallo 3 solo se ve
leyendo lo que devolvió el modelo.

### Qué hacer

- **Avisos.** Activa los avisos de error de la plataforma, que te mandan un correo cuando una
  ejecución falla. Es lo mínimo: sin aviso, un flujo roto puede pasar semanas sin que lo sepas.
- **Reintentos.** Para los fallos pasajeros de una aplicación conectada. Muchas plataformas reintentan
  solas o te dejan configurar cuántas veces y cada cuánto.
- **Ruta alternativa.** Para las respuestas del modelo que no cumplen el formato: una condición después
  del paso con LLM manda esos casos por otra rama, que los apunta aparte en lugar de seguir con ellos.
- **Pasar el caso a una persona.** La ruta alternativa termina en una persona: una fila marcada para
  revisar, un aviso, una tarea. Es lo que hace que un fallo del modelo no llegue a una acción.

Contra el fallo 4, calcula el gasto antes de activar el flujo y no dejes que un flujo escriba donde
vigila su propio disparador.

```mermaid
flowchart LR
    D["Disparador"] --> L["Paso con LLM"]
    L --> C{"¿La respuesta tiene<br/>un valor de la lista?"}
    C -->|Sí| A["Acción normal"]
    C -->|No| E["Ruta de error:<br/>apuntar el caso aparte<br/>y avisar"]
    E --> H["Una persona lo revisa"]
```

## Ejemplos

### En el proyecto conductor

Alguien propone "un dragón que vive en la fuente de mi pueblo; me lo contaba mi abuela". El modelo
devuelve `decision: depende de la fuente`, que no es ninguno de los tres valores. Sin ruta de error, la
acción escribiría ese texto en la columna de decisión, y el autor tendría que descubrirlo por
casualidad. Con la ruta de error, la condición ve que el valor no está en la lista y apunta la
propuesta en una pestaña "Para revisar a mano", con la respuesta del modelo al lado. El autor decide:
quizá es una variante del *cuélebre* de Las Brañas.

### En el mundo real

Una tienda en línea extrae con un paso de LLM la dirección de entrega de los correos de sus clientes.
Durante un mes funciona. Un día, un cliente escribe la dirección en una imagen adjunta, y el modelo
devuelve una dirección inventada con el formato correcto. Ninguna condición lo detecta, porque el
formato era bueno. Desde entonces, el flujo pide al modelo un campo más, `encontrada: si` o `no`, y las
respuestas con `no` van a una persona.

### Contraejemplo o caso límite

Un flujo copia en una hoja de cálculo los pedidos que llegan, y su disparador vigila esa misma hoja
para enviar un resumen. Cada fila nueva dispara el flujo, que añade otra fila, que lo vuelve a disparar.
En una hora agota el plan del mes. No hay ningún error en ningún paso: el fallo está en el diseño.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Activa los avisos de error en todos tus flujos, desde el primero.
- Añade una ruta de error después de cada paso con LLM cuya respuesta use una condición o una acción.
- Mira el historial a diario la primera semana.

**Cuándo no:**

- No reintentes sin límite un fallo que no es pasajero: solo gastarás tu plan.
- No confíes en que "no hay errores" significa que todo va bien: lee lo que devuelve el modelo.

## Resumen

- Los fallos habituales: el disparador no salta, una aplicación falla, el modelo responde mal o se
  agota el plan.
- El historial de ejecuciones te dice en qué paso falló cada ejecución.
- Avisos para enterarte, reintentos para lo pasajero y rutas de error para lo que el modelo no resuelve.
- Toda ruta de error termina en una persona.

## Siguiente lección

[El punto de control humano en un flujo](08-el-punto-de-control-humano-en-un-flujo.md)
