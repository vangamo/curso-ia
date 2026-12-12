---
id: PP-MM-LL                # parte, módulo y lección; coincide con la ruta del fichero
titulo: "Título de la lección"
parte: PP                   # número de la parte (01-07)
modulo: MM                  # número del módulo dentro de la parte
nivel: basico               # basico | intermedio | avanzado
tipo: teoria                # teoria | practica | herramienta | caso
esencial: pendiente         # pendiente | true | false (se decide en la revisión final del curso)
prerrequisitos: []          # identificadores PP-MM-LL, por ejemplo [02-01-03, 02-01-04]. Solo las lecciones
                            # que explican conceptos que esta usa sin volver a explicarlos, no las que
                            # simplemente la preceden en el orden de lectura. Una glosa
                            # breve que baste para seguir la lección cuenta como volver a explicarlo
volatilidad: estable        # estable | volatil (volatil en lecciones de herramienta o producto)
revisado: AAAA-MM           # año y mes de la última revisión de actualidad
---

<!--
Plantilla de lección. Copia este fichero como curso/NN-parte/NN-modulo/NN-slug-de-la-leccion.md
y sigue la guía de estilo (editorial/guia-de-estilo.md).

- Un solo concepto por lección, entre 5 y 15 minutos de lectura. Si aparece una segunda idea
  principal, divídela en dos lecciones.
- Concepto y herramienta van en lecciones distintas. Una lección sobre un producto concreto es de
  tipo herramienta y lleva volatilidad: volatil.
- Secciones obligatorias en todas las lecciones: título, "Qué vas a aprender", "La idea clave",
  "Explicación", "Ejemplos", "Resumen" y "Siguiente lección".
- "Pruébalo" es obligatoria en las lecciones de tipo practica. En las demás, inclúyela solo si aplica.
- "Cuándo sí / cuándo no" es obligatoria cuando la lección presenta una técnica, arquitectura o
  herramienta. Si no aplica, borra la sección.
- Borra todos los comentarios HTML antes de dar la lección por terminada.
-->

# Título de la lección

## Qué vas a aprender

<!-- Dos o tres puntos concretos y comprobables, en segunda persona. -->

- Qué problema resuelve ...
- Cómo funciona ...
- Cuándo conviene usar ...

## La idea clave

<!-- Una o dos frases que resumen el concepto. Si el alumno solo recuerda esto, debería bastar. -->

## Explicación

<!--
Primero el porqué (qué problema resuelve), después el cómo.
Términos ingleses habituales en la industria: en cursiva la primera vez y explicados en castellano.
Fórmulas: primero la intuición, después la fórmula y, a continuación, una lectura en palabras de
cada término.
Código: Python, identificadores en inglés y comentarios en castellano. Muestra solo los fragmentos
necesarios; el programa completo va en codigo/ con la misma ruta que la lección.
Neutralidad: si ilustras un servicio comercial, menciona al menos dos alternativas.
-->

## Ejemplos

<!--
Al menos un ejemplo; procura incluir varios. Lo ideal es combinar los tres tipos de abajo y borrar
los que no apliquen.
-->

### En el proyecto conductor

<!-- El Bestiario (Partes I a IV) o El Detective (Partes V a VII). -->

### En el mundo real

<!-- Un caso profesional o de empresa equivalente. -->

### Contraejemplo o caso límite

<!-- Dónde falla el concepto o cuándo se aplica mal. -->

## Pruébalo

<!--
Obligatoria en lecciones de tipo practica. Describe una actividad que el alumno puede ejecutar,
con el resultado esperado. Si hay código completo, enlázalo:
[código de la práctica](../../../codigo/NN-parte/NN-modulo/NN-slug-de-la-leccion/)
-->

> **En tu empresa, esto es...**
> <!-- Obligatorio en las prácticas basadas en un proyecto conductor: traduce el ejercicio a un
> caso profesional equivalente. Ejemplo: clasificar criaturas del bestiario equivale a clasificar
> los productos de un catálogo. -->

## Cuándo sí / cuándo no

<!-- Criterios explícitos para elegir esta técnica frente a sus alternativas. -->

**Cuándo sí:**

- ...

**Cuándo no:**

- ...

## Resumen

<!-- Tres a cinco puntos que repasan lo esencial de la lección. -->

- ...

## Siguiente lección

<!-- Enlace relativo a la siguiente lección. En la última lección de contenido de un módulo,
enlaza la lección de repaso. -->

[Título de la siguiente lección](NN-slug-siguiente.md)
