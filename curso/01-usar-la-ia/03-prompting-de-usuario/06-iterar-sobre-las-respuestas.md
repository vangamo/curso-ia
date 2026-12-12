---
id: 01-03-06
titulo: 'Iterar sobre las respuestas'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-03-02, 01-03-03, 01-03-04, 01-03-05]
volatilidad: estable
revisado: 2026-12
---

# Iterar sobre las respuestas

## Qué vas a aprender

- Cómo mejorar un *prompt* de forma sistemática en lugar de probar a ciegas.
- Cómo diagnosticar qué pieza del *prompt* falla a partir de la respuesta.
- Cuándo corregir en la misma conversación y cuándo empezar una nueva.

## La idea clave

Casi ningún *prompt* sale bien a la primera. Mejorarlo es un ciclo de cuatro pasos: **comparar** la
respuesta con lo que querías, **diagnosticar** qué pieza del *prompt* lo explica, **cambiar una sola
cosa** y **volver a probar**. Cambiar una cosa cada vez es lo que te permite saber qué ha funcionado.

## Explicación

### Por qué no basta con "otra vez" o "mejóralo"

Cuando una respuesta no convence, la reacción natural es pedir "hazlo mejor" o regenerarla. A veces
funciona, porque el modelo tiene cierta aleatoriedad y la segunda respuesta sale distinta. Pero no
sabes por qué ha salido mejor, ni si la próxima vez saldrá bien. Y "mejóralo" no dice al modelo qué
tiene que cambiar, así que suele cambiar lo que no hacía falta.

Iterar de forma sistemática es lo contrario: entender qué ha fallado y corregir eso.

### El ciclo de mejora

```mermaid
flowchart LR
    A[Comparar la respuesta<br/>con lo que querías] --> B[Diagnosticar<br/>qué pieza falla]
    B --> C[Cambiar<br/>una sola cosa]
    C --> D[Volver a probar]
    D --> A
```

1. **Comparar.** Antes de nada, di en una frase qué está mal: "es demasiado larga", "se inventa un
   dato", "el tono es de anuncio". Si no puedes decirlo, quizá no sabías qué querías: vuelve a la
   tarea.
2. **Diagnosticar.** Cada síntoma suele apuntar a una pieza del *prompt*:

   | Síntoma | Pieza que suele faltar o fallar |
   | --- | --- |
   | Respuesta genérica, que valdría para cualquiera | Contexto |
   | Hace otra cosa de la que querías | Tarea |
   | El enfoque o el tono no encajan | Rol o ejemplos |
   | Contenido bien, forma mal | Formato |
   | Copia detalles de un ejemplo | Ejemplos demasiado parecidos |
   | Inventa datos | Contexto, y una instrucción para admitir lo que no sabe |
   | Se salta una parte de la petición | Demasiadas tareas en un mensaje |

3. **Cambiar una sola cosa.** Si añades contexto, cambias el rol y pides otro formato a la vez, y la
   respuesta mejora, no sabrás cuál de los tres cambios ha servido. Si empeora, tampoco.
4. **Volver a probar.** Con la misma entrada, para poder comparar. Si el *prompt* se va a usar con
   entradas distintas, pruébalo además con dos o tres casos diferentes.

### En la misma conversación o en una nueva

Hay dos formas de aplicar un cambio:

- **Corregir en la conversación**: "Está bien, pero hazlo en tres frases". Es rápido y sirve para
  ajustar un resultado concreto. El modelo tiene en cuenta todo lo anterior, incluidas las respuestas
  que no te gustaban.
- **Editar el *prompt* y empezar de nuevo**: copiar el *prompt*, aplicar el cambio y enviarlo en una
  conversación limpia. Es más lento, pero es la única forma de saber si el *prompt* funciona solo, sin
  las correcciones de la conversación.

Usa la primera para sacar adelante una tarea de hoy, y la segunda cuando quieras un *prompt* que
puedas reutilizar. Al final de una conversación con muchas correcciones, puedes pedir al propio
*chatbot*: "Escribe un único *prompt* que incluya todas las correcciones que te he pedido". Luego
pruébalo en una conversación nueva.

### Pedir que razone antes de responder

En tareas con varios pasos, como un cálculo, una comparación o un problema de lógica, una técnica
clásica es pedir al modelo que explique su razonamiento antes de dar la respuesta: "Piensa paso a paso
y da la respuesta al final". Se llama **[cadena de pensamiento](../../glosario.md#c)**
(*chain of thought*) y mejora los resultados porque el modelo escribe los pasos intermedios en lugar de
saltar a la conclusión.

Los [modelos de razonamiento](../01-que-es-la-ia-hoy/09-familias-de-modelos.md) ya hacen ese trabajo
por su cuenta antes de responder. Con ellos, pedirlo no suele mejorar nada. Si tu *chatbot* te deja
elegir modelo y una tarea de varios pasos sale mal, prueba primero con un modelo de razonamiento antes
que con un *prompt* más largo.

## Ejemplos

### En el proyecto conductor

Pides a un *chatbot*: "Escribe la descripción del kappa para el bestiario". La respuesta tiene cuatro
párrafos y habla del pepino como su comida favorita.

1. **Comparar:** demasiado larga y con un detalle que no está en el canon.
2. **Diagnosticar:** la longitud es un problema de formato; el pepino, de contexto, porque el modelo no
   sabe qué rasgos admite el canon.
3. **Cambiar una cosa:** primero el contexto, que es lo grave. Añades los rasgos de la
   [ficha del kappa](../../../proyectos/el-bestiario/criaturas/kappa.md) y "usa solo estos rasgos".
4. **Probar:** el pepino desaparece. La respuesta sigue siendo larga.

En la siguiente vuelta añades el formato: "un párrafo de tres o cuatro frases". Ahora sabes qué ha
resuelto cada cambio, y el *prompt* final está listo para otras criaturas.

### En el mundo real

Una analista pide un resumen semanal de incidencias a partir de una tabla. Las cifras del resumen no
cuadran con la tabla. En lugar de pedir "revísalo", diagnostica: la tarea pedía resumir y calcular a la
vez. Separa la tarea en dos mensajes: primero los totales por categoría, que comprueba, y después el
resumen a partir de esos totales. Las cifras ya cuadran.

### Contraejemplo o caso límite

Una persona lleva veinte mensajes corrigiendo un texto en la misma conversación: "más corto", "ahora
más formal", "vuelve a poner lo de antes", "no, así no". El modelo mezcla instrucciones contradictorias
de distintos momentos y el texto empeora. Cuando una conversación se enreda, es mejor resumir lo que
quieres en un *prompt* nuevo y empezar de cero.

## Pruébalo

Calcula unos 15 minutos con cualquier *chatbot*.

1. Elige una tarea real que repitas a menudo, como un correo o un resumen, y escribe un primer *prompt*
   sin pensarlo mucho.
2. Aplica el ciclo al menos tres veces. En cada vuelta, anota en una línea el síntoma, la pieza que
   cambias y el resultado.
3. Al final, prueba el *prompt* definitivo en una conversación nueva, con un caso distinto. ¿Sigue
   funcionando sin las correcciones?

Guarda el *prompt* final: lo usarás en la práctica del módulo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando vas a reutilizar el *prompt*: merece la pena dejarlo bien.
- Cuando no sabes por qué una respuesta falla y necesitas encontrar la causa.

**Cuándo no:**

- Para una tarea única y sencilla: una corrección en la conversación basta.
- Si después de varias vueltas no mejora, quizá la tarea no es adecuada para un *chatbot* o necesita
  otro modelo, no otro *prompt*.

## Resumen

- Mejorar un *prompt* es un ciclo: comparar, diagnosticar, cambiar una sola cosa y volver a probar.
- Cada síntoma de la respuesta apunta a una pieza del *prompt*.
- Corrige en la conversación para la tarea de hoy; edita y prueba en limpio para un *prompt* reutilizable.
- Pedir que razone paso a paso ayuda en tareas de varios pasos, salvo con modelos de razonamiento.

## Siguiente lección

[Errores comunes](07-errores-comunes.md)
