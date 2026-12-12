---
id: 01-04-03
titulo: 'El bucle externo: planificar, revisar, repetir'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-02]
volatilidad: estable
revisado: 2026-12
---

# El bucle externo: planificar, revisar, repetir

## Qué vas a aprender

- Qué es el bucle externo de un agente: el plan, la revisión del resultado y la decisión de repetir o
  terminar.
- Cómo se anidan los dos bucles y cómo distinguir una acción de una iteración.
- Por qué la revisión del bucle externo es el punto donde más puedes ayudar al agente.

## La idea clave

El **[bucle externo](../../glosario.md#b)** es el ciclo de más alto nivel de un agente: hace un plan,
ejecuta una parte con el bucle interno, revisa si el resultado cumple el encargo y decide si lo da por
bueno o vuelve a intentarlo. Una acción del bucle interno es un paso con una herramienta; una iteración
del bucle externo es volver a trabajar sobre un resultado que no era suficiente.

## Explicación

### Del paso a la tarea

En la lección anterior viste el [bucle interno](02-el-bucle-interno-observar-razonar-actuar.md): mirar,
decidir y actuar, una y otra vez. Ese bucle sabe dar el siguiente paso, pero no sabe por sí solo si la
tarea está bien hecha. Para eso hace falta un segundo ciclo, por encima del primero, que mira el
conjunto. Tiene tres momentos:

1. **Planificar.** El agente divide el encargo en partes y decide el orden. Por ejemplo: "Primero busco
   las fuentes, después redacto cada sección, al final compruebo las citas".
2. **Revisar.** Cuando termina una parte, o todo, compara lo que tiene con lo que se le pidió. ¿Están
   todas las secciones? ¿Cada afirmación tiene su fuente? ¿Cumple el formato?
3. **Decidir.** Si el resultado no basta, vuelve a trabajar: corrige el plan, rehace una parte o busca
   lo que falta. Si basta, termina y te entrega el resultado.

### Dos bucles, uno dentro del otro

Los dos bucles están anidados: cada iteración del bucle externo contiene muchas vueltas del bucle
interno.

```mermaid
flowchart TB
    P[Planificar] --> E
    subgraph E[Ejecutar: bucle interno]
        direction LR
        O[Observar] --> R[Razonar] --> A[Actuar]
        A --> O
    end
    E --> V[Revisar el resultado<br/>contra el encargo]
    V -->|No basta| P
    V -->|Basta| F[Entregar]
```

Esta diferencia te ayuda a leer lo que hace un agente:

| | Bucle interno | Bucle externo |
| --- | --- | --- |
| Unidad | Una acción con una herramienta | Una iteración sobre el resultado |
| Pregunta que responde | ¿Qué hago ahora? | ¿Está bien lo que llevo? |
| Cuánto dura | Segundos | Minutos u horas |
| Cómo se ve | "Buscando...", "Abriendo...", "Escribiendo..." | "He revisado el borrador y faltan dos fuentes; voy a buscarlas", o un plan que se actualiza |
| Si falla | Una acción inútil o repetida | Un resultado que no cumple el encargo, o que se da por bueno sin serlo |

### Cómo se ve desde fuera

Muchos productos muestran el plan al principio, como una lista de tareas, y la van marcando a medida que
avanzan. Cuando el agente añade una tarea nueva a la lista, cambia el orden o vuelve a una tarea ya
marcada, estás viendo el bucle externo. También lo ves en frases de revisión, como "He comprobado el
documento y la tabla no coincide con el texto; la corrijo", seguidas de nuevas acciones.

Algunos productos te enseñan el plan antes de empezar y te dejan cambiarlo. Ya lo viste en la
[investigación profunda](../02-chatbots-y-asistentes/11-investigacion-profunda.md). Ese momento es una
revisión del bucle externo en la que participas tú: corregir el plan cuesta un minuto y ahorra una tarea
entera mal enfocada.

### La revisión es tan buena como el criterio

El punto débil del bucle externo es la revisión. Un agente revisa su trabajo con el mismo modelo que lo
ha hecho, y puede darlo por bueno aunque no lo sea. Por eso el criterio de revisión es lo más útil que
puedes darle en el encargo. Compara:

- "Escribe un informe sobre los proveedores." El agente no sabe cuándo ha terminado y decidirá por su
  cuenta.
- "Escribe un informe sobre los tres proveedores, con el precio anual de cada uno y la fuente de cada
  precio. Antes de entregarlo, comprueba que los tres precios tienen fuente." Ahora la revisión tiene
  una lista que comprobar.

Es la misma idea que los criterios de éxito de la tarea, en la lección
[Rol y tarea](../03-prompting-de-usuario/02-rol-y-tarea.md), aplicada a un trabajo de muchos pasos. Y
aun así, la última revisión es tuya: el agente puede creer que ha terminado sin haberlo hecho. Esa señal
la verás en [Cuando el bucle falla](13-cuando-el-bucle-falla.md).

## Ejemplos

### En el proyecto conductor

Encargas a un agente: "Escribe el capítulo de Las Brañas para una guía del mundo, a partir del canon y de
las fichas de sus tres criaturas. Comprueba al final que cada rasgo que menciones está en su ficha". El
agente planifica: leer el canon, leer las tres fichas, escribir y comprobar. Ejecuta: diez o doce
acciones de lectura y escritura. Revisa: descubre que ha escrito que el trasgu "guarda tesoros", y que
ese rasgo es del [cuélebre](../../../proyectos/el-bestiario/criaturas/cuelebre.md). Decide repetir:
corrige el párrafo y vuelve a comprobar. Esa corrección es una iteración del bucle externo. Las lecturas
y las escrituras eran acciones del bucle interno.

### En el mundo real

Un equipo de márketing pide a un agente una presentación de diez diapositivas con los datos de ventas
del trimestre. El agente hace el plan, crea las diapositivas y, al revisar, observa que la gráfica de la
diapositiva 4 no suma lo mismo que la tabla de la 3. Vuelve a calcular, corrige la gráfica y repasa las
demás. Sin el criterio "las cifras de las gráficas deben coincidir con las tablas" en el encargo,
probablemente no habría revisado eso.

### Contraejemplo o caso límite

Un agente entrega un informe y dice "He verificado todas las fuentes". En su lista de acciones no aparece
ninguna lectura después de redactar. El agente ha dado por buena la revisión sin hacerla: ha escrito que
revisaba, pero no ha vuelto a actuar. Una revisión del bucle externo que no va seguida de acciones nuevas,
cuando el resultado tenía fallos, no es una revisión.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Incluye en el encargo cómo comprobar el resultado: es lo que usará el agente en su revisión.
- Si el producto te enseña el plan antes de empezar, léelo y corrígelo.

**Cuándo no:**

- No confíes en que el agente ha revisado solo porque lo dice: busca en sus acciones que haya vuelto a
  trabajar.
- No pidas criterios que el agente no puede comprobar con sus herramientas, como "que le guste a mi
  jefe".

## Resumen

- El bucle externo planifica, revisa el resultado contra el encargo y decide si repetir o terminar.
- Cada iteración del bucle externo contiene muchas acciones del bucle interno.
- Una acción es un paso con una herramienta; una iteración es volver a trabajar sobre un resultado.
- La revisión es el punto débil: dale al agente un criterio en el encargo y revisa tú al final.

## Siguiente lección

[Autonomía y control](04-autonomia-y-control.md)
