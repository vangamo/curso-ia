---
id: 01-03-04
titulo: 'Ejemplos'
parte: 01
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-03-01]
volatilidad: estable
revisado: 2026-12
---

# Ejemplos

## Qué vas a aprender

- Por qué un ejemplo a veces explica mejor que una descripción.
- Cuántos ejemplos dar y cómo elegirlos.
- Cuándo los ejemplos hacen que el modelo copie en lugar de entender.

## La idea clave

Incluir en el *prompt* uno o varios ejemplos del resultado que quieres se llama ***[few-shot](../../glosario.md#f)***.
Un ejemplo transmite de golpe el tono, la longitud y la estructura que costaría mucho describir. Pero
el modelo imita los ejemplos con mucha fidelidad, también en lo que no querías: elígelos variados y
di qué tienen que copiar y qué no.

## Explicación

### Mostrar en lugar de describir

Intenta describir con palabras el estilo de las descripciones de un catálogo: "breves, con un toque de
humor pero sin chistes, empezando por el beneficio, sin adjetivos exagerados…". El modelo entenderá
algo parecido, pero no exactamente lo que tienes en la cabeza. Si en lugar de eso le das dos
descripciones del catálogo y le pides una tercera "con el mismo estilo", el resultado se parecerá
mucho más.

Los modelos de lenguaje son muy buenos continuando patrones. Un ejemplo es el patrón más directo que
puedes darles. Por eso los ejemplos funcionan especialmente bien para:

- **El estilo y el tono**, que son difíciles de describir.
- **Una estructura fija**, como la de una ficha o un registro.
- **Una clasificación**, cuando las categorías tienen matices: un ejemplo de cada categoría aclara
  dónde está la frontera.

Sin ejemplos, se habla de ***zero-shot***: el modelo tiene solo la descripción de la tarea. Con uno, de
*one-shot*, y con varios, de *few-shot*. Los nombres vienen de la investigación, pero la idea es la de
cualquier encargo: "hazlo como este".

### Cuántos ejemplos

- **Ninguno**, si la tarea es habitual y el formato es sencillo: resumir, traducir, responder una
  pregunta.
- **Uno**, si quieres fijar un formato o un tono. Es lo más frecuente.
- **Dos a cinco**, si los ejemplos tienen que cubrir casos distintos, como las categorías de una
  clasificación o entradas de distinta longitud.

Más de cinco rara vez mejora el resultado en un *chatbot* y alarga mucho el *prompt*.

### El riesgo: que copie demasiado

El modelo no distingue entre lo que querías que imitara y lo que estaba en el ejemplo por casualidad.
Si tus dos ejemplos de descripción empiezan por "Descubre", las siguientes también empezarán por
"Descubre". Si los dos tratan de zapatillas, puede colar detalles de zapatillas en la descripción de
una mochila. Si los dos tienen tres frases, todas las demás tendrán tres frases.

Para evitarlo:

1. **Varía los ejemplos** en todo lo que no tiene que repetirse: tema, longitud, primera palabra.
2. **Di qué copiar.** "Imita el tono y la estructura de estos ejemplos, no su contenido".
3. **Marca los ejemplos como ejemplos**, con un delimitador, para que el modelo no los tome por parte
   de la tarea: `<ejemplo>…</ejemplo>`.
4. **Usa ejemplos buenos.** Si el ejemplo tiene un error, el modelo lo repetirá.

### Ejemplos de entrada y salida

Cuando la tarea es transformar algo, el ejemplo más útil muestra las dos cosas: la entrada y la salida
que esperas. Así el modelo ve qué tiene que hacer con cada parte.

```text
Clasifica cada comentario como "queja", "sugerencia" o "elogio".

<ejemplo>
Comentario: La app se cierra cada vez que intento pagar.
Clase: queja
</ejemplo>
<ejemplo>
Comentario: Estaría bien poder pagar con el móvil.
Clase: sugerencia
</ejemplo>

Comentario: El nuevo diseño es mucho más claro, gracias.
Clase:
```

## Ejemplos

### En el proyecto conductor

Para que un *chatbot* describa nuevas criaturas de _El Bestiario_ con el estilo del canon, dale dos
descripciones del canon de criaturas distintas, por ejemplo la del
[basilisco](../../../proyectos/el-bestiario/criaturas/basilisco.md) y la del
[trasgu](../../../proyectos/el-bestiario/criaturas/trasgu.md): una serpiente peligrosa y un duende
travieso. Si le dieras dos serpientes, tendería a describir cualquier criatura con escamas o con
veneno. Al elegir dos criaturas muy distintas, el modelo entiende que lo que se repite es el estilo:
frases cortas, rasgos de la tradición y nada de adornos.

Añade una indicación: "Imita la longitud y el estilo, no los rasgos". Sin ella, alguna descripción
nueva acabará teniendo una "enemiga" como la comadreja del basilisco.

### En el mundo real

Una gestoría quiere que un *chatbot* redacte las respuestas a consultas frecuentes con su estilo
habitual. En lugar de describirlo, pega tres respuestas que ya envió, a consultas distintas: una sobre
el IVA, otra sobre una baja y otra sobre plazos. Las respuestas nuevas salen con el mismo saludo, la
misma forma de citar la norma y la misma despedida.

### Contraejemplo o caso límite

Una persona pide titulares para un blog y da como ejemplo cinco titulares que empiezan por "Las 10
claves de…". Todos los titulares que recibe tienen esa forma, aunque ella quería variedad. Los
ejemplos eran demasiado parecidos entre sí. Si quieres variedad, o das ejemplos variados o no das
ejemplos y describes lo que buscas.

## Pruébalo

Calcula unos 10 minutos con cualquier *chatbot*.

1. Pide: "Escribe la descripción de una criatura de fantasía para un bestiario: una lechuza gigante
   de los bosques". Guarda la respuesta.
2. En otra conversación, pide lo mismo, pero añade antes las descripciones del basilisco y del trasgu
   de las fichas enlazadas, entre etiquetas `<ejemplo>`, y la indicación "Imita la longitud y el
   estilo, no los rasgos".
3. Compara las dos descripciones. ¿Cuál encajaría mejor en el bestiario? ¿Ha copiado algo de los
   ejemplos que no debía?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando el estilo, el tono o la estructura son difíciles de describir.
- Cuando necesitas que muchos resultados tengan la misma forma.
- En clasificaciones con categorías que tienen matices.

**Cuándo no:**

- Cuando buscas variedad o ideas nuevas: los ejemplos las limitan.
- Cuando no tienes ejemplos buenos: un mal ejemplo empeora el resultado.
- En tareas habituales con formato sencillo, donde la descripción basta.

## Resumen

- Dar ejemplos en el *prompt* (*few-shot*) transmite estilo, tono y estructura mejor que una descripción.
- Uno basta para fijar un formato; varios, para cubrir casos distintos.
- El modelo copia todo lo que se repite en los ejemplos: varíalos y di qué tiene que imitar.
- Delimita los ejemplos y, si la tarea transforma algo, muestra la entrada y la salida.

## Siguiente lección

[Formato de salida](05-formato-de-salida.md)
