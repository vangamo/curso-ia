---
id: 01-04-16
titulo: 'Sin plan de pago: haz tú de orquestador'
parte: 01
modulo: 04
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [01-04-02, 01-04-03, 01-04-04, 01-04-11, 01-04-13]
volatilidad: estable
revisado: 2026-12
---

# Sin plan de pago: haz tú de orquestador

## Qué vas a aprender

- Cómo repartir a mano una tarea grande entre varias conversaciones, cada una con su propio contexto.
- Qué hace un orquestador, haciéndolo tú: dividir, encargar, reunir y revisar.
- Qué se pierde y qué se gana frente a un agente con subagentes.

## La idea clave

Un subagente es, en el fondo, un agente con un contexto limpio y un encargo propio. Una conversación
nueva de un *chatbot* también tiene un contexto limpio. Si abres una conversación por región y otra para
reunir los resultados, y decides tú qué va en cada una, estás haciendo de orquestador. Es más lento, pero
ves con claridad qué hace cada parte del sistema.

## Explicación

Esta lección es **opcional**. Es la alternativa gratuita de la práctica
[Crea la guía de El Bestiario](15-crea-la-guia-de-el-bestiario.md), para quien no tiene un plan de pago
con subagentes. Si has hecho esa práctica, puedes saltártela.

En la lección [Orquestación y subagentes](11-orquestacion-y-subagentes.md) viste que un orquestador
divide, encarga, reúne y revisa. En esta práctica repartes esos papeles así:

| Papel | Quién lo hace |
| --- | --- |
| Orquestador: dividir y encargar | Tú |
| Subagentes: un capítulo por región | Siete conversaciones nuevas del *chatbot*, una por región |
| Orquestador: reunir y revisar | Una conversación más, con los siete capítulos, y tú al final |

Los dos bucles siguen ahí, aunque cambia quién hace cada uno:

- **El bucle interno** es el de cada conversación. Si tu *chatbot* busca en internet o lee archivos,
  verás sus acciones. Si solo responde, su bucle interno es una sola vuelta: leer lo que le das y
  escribir.
- **El bucle externo** es tuyo: revisas cada capítulo y decides si vale o si vuelves a encargarlo. Cada
  vez que pides a una conversación que rehaga su capítulo, es una iteración del bucle externo.

Funciona con el plan gratuito de cualquier *chatbot* que admita archivos adjuntos. Si tiene
[proyectos](../02-chatbots-y-asistentes/01-proyectos-organizar-el-trabajo-por-temas.md), crea uno para
la guía y abre en él todas las conversaciones: así el canon y la plantilla están siempre a mano.

## Ejemplos

### En el mundo real

Un jefe de equipo sin acceso a agentes de pago tiene que preparar el informe trimestral con una sección
por cada uno de sus cinco proyectos. Abre una conversación por proyecto, con los documentos de ese
proyecto y la misma estructura de sección. Después pega las cinco secciones en otra conversación y le
pide que escriba el resumen general y señale contradicciones entre secciones. Tarda más que con un
agente, pero sabe exactamente qué documentos ha usado cada sección.

## Pruébalo

Calcula entre 60 y 90 minutos. Funciona con el plan gratuito de cualquier *chatbot* que admita archivos
adjuntos.

> **Si trabajas con tu propio mundo...**
> Esta práctica usa las regiones, las criaturas y las fichas del canon. Tendrás que adaptar la plantilla
> de la guía y los encargos a tu versión.

### Paso 1: prepara los encargos

Abre la [plantilla de la guía](../../../proyectos/el-bestiario/guia/_plantilla.md) y el
[canon](../../../proyectos/el-bestiario/README.md). Para cada región necesitas:

- La plantilla de la guía.
- La sección de esa región en la descripción ampliada del canon.
- Las fichas de sus criaturas, de [`criaturas/`](../../../proyectos/el-bestiario/criaturas/).

Este es el encargo de cada capítulo. Solo cambia la región:

```text
Eres el redactor de un capítulo de la guía del mundo de El Bestiario, un mundo de fantasía basado en
mitologías y folclore de dominio público.

Tarea: escribe el capítulo de la región [NOMBRE DE LA REGIÓN] siguiendo la estructura de los capítulos
de región de la plantilla que te adjunto: una parte "Tradición" y una parte "Juego".

Reglas:
1. En "Tradición", usa solo lo que dicen el canon y las fichas que te adjunto. No añadas criaturas,
   rasgos ni fuentes que no estén en ellos.
2. "Juego" empieza con "Diseño de juego: no procede de las fuentes." y debe ser coherente con el
   hábitat y el comportamiento de cada ficha.
3. Enlaza cada criatura con su ficha, con el formato [Nombre](criaturas/id.md).

Antes de entregar, comprueba que mencionas todas las criaturas de las fichas adjuntas y ninguna más.
Devuelve solo el capítulo, en Markdown.
```

### Paso 2: encarga los siete capítulos

1. Abre una conversación **nueva** por región. Cada una debe empezar con el contexto limpio: no reutilices
   una conversación que ya tenga otra región.
2. Adjunta los archivos de esa región, pega el encargo y envíalo.
3. Guarda cada capítulo en un documento, en el orden del canon.

Copia esta tabla y rellénala mientras trabajas:

| Qué observar | Lo que has visto |
| --- | --- |
| Una acción del bucle interno en alguna conversación (o "una sola vuelta", si solo respondió) | |
| Una iteración del bucle externo: un capítulo que revisaste y pediste rehacer | |
| Alguna señal de [Cuando el bucle falla](13-cuando-el-bucle-falla.md) y qué hiciste | |

Antes de pasar al paso 3, revisa cada capítulo por encima: ¿tiene las dos partes? ¿Están todas sus
criaturas? Si alguno falla, pídele a su conversación que lo rehaga con una instrucción concreta. Esa es
tu primera iteración del bucle externo.

### Paso 3: reúne y revisa

Abre una conversación nueva para el papel de orquestador final. Adjunta la plantilla de la guía, el canon
y las 22 fichas, pega los siete capítulos y pide:

```text
Estos son los siete capítulos de región de la guía del mundo de El Bestiario. Con ellos, con el canon y
con las fichas adjuntas:
1. Escribe la presentación del mundo, el índice de criaturas y las fuentes, siguiendo la plantilla.
2. Comprueba que están las 22 criaturas, cada una en su región, que el índice coincide con las fichas en
   tipo, tamaño y nivel de desafío, y que ningún capítulo contradice a otro.
3. Devuelve primero la lista de problemas que encuentres en los capítulos, sin corregirlos, y después
   las tres secciones nuevas.
```

Si la lista de problemas señala un capítulo, vuelve a su conversación y pide la corrección. No la
corrijas en la conversación final: así cada capítulo sigue teniendo una sola fuente.

### Paso 4: comprueba la guía con el canon

Junta la presentación, los siete capítulos, el índice y las fuentes en un documento. Haz las mismas
comprobaciones del paso 4 de [Crea la guía de El Bestiario](15-crea-la-guia-de-el-bestiario.md), con su
tabla, y guarda la guía junto a tu biblioteca de *prompts*.

### Qué has perdido y qué has ganado

- **Has perdido** el reparto automático, el trabajo en paralelo y bastante tiempo: un agente con
  subagentes lanza los siete capítulos a la vez y los reúne solo.
- **Has ganado** ver exactamente qué contexto tenía cada parte, qué hizo cada una y dónde se revisó. Es lo
  que en un agente con subagentes queda escondido, y es la mejor forma de entender qué hace un
  orquestador.

> **En tu empresa, esto es...**
> Repartir un documento en varias conversaciones con la misma plantilla y reunirlo en otra es una forma
> barata de preparar informes por áreas, manuales o documentación sin agentes de pago. Y te da control
> sobre qué documentos ve cada parte, algo útil cuando no todos los datos pueden mezclarse.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando no tienes un plan con subagentes y la tarea se divide en partes independientes.
- Cuando quieres controlar exactamente qué información ve cada parte.

**Cuándo no:**

- Con muchas partes, como cuarenta empresas: hacer de orquestador a mano deja de compensar.
- Si las partes dependen unas de otras: el problema de coherencia es el mismo que con subagentes.

## Resumen

- Una conversación nueva tiene un contexto limpio, como un subagente.
- Haciendo tú de orquestador, divides, encargas, reúnes y revisas a mano.
- El bucle externo es tuyo: cada capítulo que pides rehacer es una iteración.
- Pierdes rapidez y paralelismo; ganas ver con claridad qué hace cada parte del sistema.

## Siguiente lección

[Repaso: Agentes desde el usuario](17-repaso.md)
