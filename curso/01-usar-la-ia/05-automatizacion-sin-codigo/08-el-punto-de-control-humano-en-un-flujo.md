---
id: 01-05-08
titulo: 'El punto de control humano en un flujo'
parte: 01
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-05-07, 01-04-04]
volatilidad: estable
revisado: 2026-12
---

# El punto de control humano en un flujo

## Qué vas a aprender

- En qué lugar de un flujo hace falta que una persona revise antes de seguir.
- Qué formas toma esa revisión: una aprobación, una hoja de revisión o un borrador.
- Cuándo se puede quitar y cuándo no.

## La idea clave

Pon un punto de control humano justo antes de cualquier acción que afecte a otras personas o que no se
pueda deshacer, sobre todo si la decide un paso con LLM. La forma más sencilla es que el flujo prepare
el resultado y lo deje a la espera, en lugar de ejecutarlo.

## Explicación

En la lección [Autonomía y control](../04-agentes-desde-el-usuario/04-autonomia-y-control.md) del
Módulo 4 viste el **[punto de control humano](../../glosario.md#p)**: el momento en que un agente se
detiene y espera a que una persona revise o confirme. En un flujo cumple la misma función. Además,
es más fácil de colocar, porque los pasos son fijos y sabes de antemano cuáles son peligrosos.

### Dónde ponerlo

Recorre tu flujo y, para cada acción, hazte dos preguntas:

1. **¿Afecta a otras personas?** Un correo a un cliente, un mensaje a un grupo, una publicación, un
   cambio en un documento compartido.
2. **¿Se puede deshacer?** Un correo enviado no se recupera; una fila añadida a tu hoja, sí. Borrar,
   pagar y publicar tampoco tienen vuelta atrás.

Si la respuesta a la primera es sí o a la segunda es no, y lo que decide la acción sale de un paso con
LLM, pon el punto de control justo antes de esa acción. Las acciones que solo te afectan a ti y se
pueden deshacer, como apuntar algo en tu propia hoja, pueden ir sin él.

### Tres formas de hacerlo

- **Preparar en lugar de ejecutar.** El flujo deja el resultado listo pero sin enviar: un borrador de
  correo en lugar del correo, una fila con el estado "pendiente" en lugar del cambio aplicado. La
  persona revisa cuando puede y ejecuta lo bueno. Funciona en todas las plataformas y en cualquier
  plan.
- **Hoja de revisión.** Una variante para muchos casos: el flujo apunta cada caso con la decisión del
  modelo, y la persona los repasa juntos, por ejemplo una vez al día. Puede marcar cada fila como
  aprobada o no, y un segundo flujo puede actuar solo sobre las aprobadas.
- **Aprobación en el flujo.** Algunas plataformas tienen un paso que detiene la ejecución, envía un
  mensaje con dos botones, aprobar o rechazar, y sigue según la respuesta. Es más cómodo, pero no
  siempre está en los planes gratuitos.

```mermaid
flowchart LR
    L["Paso con LLM<br/>decide"] --> P["Preparar el resultado<br/>(borrador o fila pendiente)"]
    P --> H{"Una persona revisa"}
    H -->|Aprueba| A["Acción<br/>enviar, publicar, cambiar"]
    H -->|Rechaza| N["No se hace nada<br/>o se corrige"]
```

### Cuándo se puede quitar

Un punto de control cuesta: alguien tiene que revisar, y el flujo es más lento. Si después de muchas
ejecuciones la persona aprueba siempre lo que propone el modelo, puedes plantearte quitarlo. Hazlo con
tres condiciones:

- has revisado un número de casos suficiente para fiarte, incluidos casos raros;
- la acción se puede deshacer o su error cuesta poco;
- sigues mirando el historial y una muestra de resultados de vez en cuando.

En las acciones que no se pueden deshacer y afectan a otras personas, no lo quites: el modelo puede
fallar en el caso número mil aunque haya acertado en los novecientos noventa y nueve anteriores.

## Ejemplos

### En el proyecto conductor

En el flujo de propuestas de criatura, la acción añade una fila a la hoja de revisión con el estado
"pendiente". Esa es la forma "preparar en lugar de ejecutar": el modelo no añade nada al canon, solo
propone. El autor abre la hoja, lee la propuesta y la decisión del modelo, y cambia el estado a
"aprobada" o "rechazada". Solo una criatura aprobada pasa al canon, y la pasa el autor a mano, con la
[plantilla de ficha](../../../proyectos/el-bestiario/criaturas/_plantilla.md). Aunque el modelo diga
`aceptable`, el punto de control se queda: añadir una criatura al canon cambia el material de todas las
prácticas.

### En el mundo real

Una inmobiliaria responde con un flujo a las preguntas que llegan por su web. Al principio, el flujo
enviaba directamente la respuesta redactada por el modelo, y una vez prometió una visita en un piso
ya alquilado. Ahora el flujo deja la respuesta como borrador en el correo del agente responsable, que
la revisa y la envía. Tarda unos minutos más y ya no promete lo que no puede cumplir.

### Contraejemplo o caso límite

Un flujo pide aprobación para cada fila que apunta en una hoja de gastos personal. A la semana, su
dueño aprueba sin leer, porque son decenas al día. Un punto de control que se aprueba sin mirar no
controla nada. Aquí sobraba: la acción solo le afectaba a él y se podía corregir. Mejor revisar la hoja
una vez a la semana.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Antes de enviar, publicar, pagar o borrar, si lo decide un paso con LLM.
- Antes de cualquier acción que llegue a otras personas.
- En los primeros días de cualquier flujo nuevo, aunque luego lo quites.

**Cuándo no:**

- En acciones que solo te afectan a ti y se pueden deshacer.
- Cuando hay tantos casos que nadie los revisará de verdad: cambia a una hoja de revisión o a una
  muestra.

## Resumen

- El punto de control humano va justo antes de las acciones que afectan a otros o no se pueden deshacer.
- La forma más sencilla es preparar el resultado en lugar de ejecutarlo.
- Una hoja de revisión sirve para muchos casos; un paso de aprobación, si la plataforma lo tiene.
- Solo se quita en acciones reversibles y de poco riesgo, tras muchas ejecuciones revisadas.

## Siguiente lección

[Crea tu automatización](09-crea-tu-automatizacion.md)
