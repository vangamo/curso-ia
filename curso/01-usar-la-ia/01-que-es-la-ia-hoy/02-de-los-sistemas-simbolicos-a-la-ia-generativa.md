---
id: 01-01-02
titulo: 'De los sistemas simbólicos a la IA generativa'
parte: 01
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# De los sistemas simbólicos a la IA generativa

## Qué vas a aprender

- Cuál es el gran cambio de enfoque en la historia de la IA: de escribir reglas a aprender de datos.
- Qué etapas ha atravesado la IA desde los años 50 hasta los chatbots actuales.
- Por qué la IA generativa parece nueva aunque se apoya en setenta años de trabajo.

## La idea clave

Durante décadas, hacer una máquina "inteligente" consistía en escribirle reglas. El avance que nos
ha traído hasta los chatbots actuales fue dejar de escribir las reglas y hacer que la máquina
aprenda los patrones a partir de ejemplos.

## Explicación

Si tu primer contacto con la IA fue un chatbot, es fácil pensar que la IA nació hace unos pocos
años. No es así: la pregunta de si una máquina puede pensar tiene más de setenta años, y la
respuesta ha cambiado de enfoque varias veces. Conocer esos cambios te ayuda a entender qué hace
bien la IA actual y qué no.

### Primera etapa: las reglas (años 50 a 80)

En 1950, el matemático Alan Turing se preguntó si una máquina podría pensar y propuso una prueba,
conocida hoy como la [prueba de Turing](https://es.wikipedia.org/wiki/Prueba_de_Turing): si en una
conversación por escrito no distingues a la máquina de una persona, la máquina se comporta de forma
inteligente. En 1956, un grupo de investigadores se reunió en la Universidad de Dartmouth, en
Estados Unidos, y bautizó el campo como **[inteligencia artificial](../../glosario.md#i)**.

La idea dominante de esa época era que el pensamiento consiste en manipular símbolos siguiendo
reglas, como en la lógica o en las matemáticas. Por eso a este enfoque se le llama **[IA simbólica](../../glosario.md#i)**.
Una persona experta escribía las reglas y la máquina las aplicaba sin cansarse:

- "Si el paciente tiene fiebre y una infección bacteriana, recomienda este antibiótico."
- "Si la pieza está amenazada y no está protegida, muévela."

Con reglas se construyó también el primer chatbot. En 1966, Joseph Weizenbaum presentó
[ELIZA](https://es.wikipedia.org/wiki/ELIZA), un programa que imitaba a un psicoterapeuta: buscaba
palabras clave en tus frases y te las devolvía en forma de pregunta. Si escribías "estoy triste por
mi madre", respondía algo como "¿por qué dices que estás triste por tu madre?". No entendía nada,
pero mucha gente sintió que la escuchaba.

En los años 70 y 80, este enfoque dio lugar a los **[sistemas expertos](../../glosario.md#s)**, programas con cientos o
miles de reglas que ayudaban a diagnosticar enfermedades o a configurar equipos informáticos. Si has
jugado a [Akinator](https://es.wikipedia.org/wiki/Akinator), el genio que adivina en qué personaje
estás pensando, has visto algo parecido: hace preguntas y va descartando opciones según tus
respuestas. A diferencia de un sistema experto clásico, Akinator además aprende de las partidas de
los jugadores.

Las reglas llegaron también a los videojuegos. En los 80 se popularizaron las
[aventuras conversacionales](https://es.wikipedia.org/wiki/Aventura_conversacional), juegos de texto
como [Zork](https://es.wikipedia.org/wiki/Zork) o, en España, los de
[Aventuras AD](https://es.wikipedia.org/wiki/Aventuras_AD), en los que escribías órdenes como "coge
la llave" o "abre la puerta". El juego las interpretaba con reglas gramaticales escritas a mano, y
si usabas una palabra que no estaba prevista, respondía que no te entendía.

Todos estos sistemas funcionaban bien en tareas acotadas, pero tenían un límite claro: alguien tenía
que escribir cada regla. El mundo real tiene demasiados casos, y cada regla nueva podía chocar con
las anteriores.

Las promesas iniciales fueron muy ambiciosas y los resultados no llegaron al ritmo esperado. La
financiación se redujo en dos ocasiones, a mediados de los 70 y a finales de los 80. A esos periodos
de desencanto se les llama **[inviernos de la IA](../../glosario.md#i)**.

### Segunda etapa: aprender de los datos (años 90)

La alternativa era darle la vuelta al problema: en lugar de escribir las reglas, darle a la máquina
muchos ejemplos y dejar que encuentre los patrones por su cuenta. Es el **[aprendizaje automático](../../glosario.md#a)**
(_machine learning_).

Piensa en un filtro de correo no deseado. Con reglas, alguien tendría que escribir "si el mensaje
contiene la palabra _gratis_ y tres signos de exclamación, es _spam_", y los remitentes de _spam_
cambiarían las palabras al día siguiente. Con aprendizaje automático, el filtro analiza miles de
mensajes ya marcados como deseados o no deseados y aprende qué combinaciones delatan el _spam_,
incluidas algunas en las que ninguna persona habría pensado.

En los años 90, el aumento de los datos disponibles y de la capacidad de cálculo hizo práctico este
enfoque, que se popularizó en filtros de correo, sistemas de recomendación y detección de fraude.

### Tercera etapa: el aprendizaje profundo (2012)

Una de las técnicas de aprendizaje automático, las **[redes neuronales](../../glosario.md#r)**, existía desde los años 50.
Se inspira de forma muy libre en el cerebro: muchas unidades sencillas conectadas en capas, que
ajustan sus conexiones a medida que ven ejemplos. Durante décadas fueron poco prácticas, porque
necesitaban más datos y más cálculo de los que había.

En 2012, [AlexNet](https://es.wikipedia.org/wiki/AlexNet), una red neuronal de muchas capas creada
por Alex Krizhevsky, Ilya Sutskever y Geoffrey Hinton en la Universidad de Toronto, ganó con gran
ventaja ImageNet, un concurso de reconocimiento de imágenes. Se entrenó con más de un millón de fotos
y con procesadores gráficos, los mismos chips que se usaban para los videojuegos. Fue el inicio de la popularidad del **[aprendizaje profundo](../../glosario.md#a)** (_deep
learning_), llamado así por el número de capas de sus redes. En pocos años mejoró de forma enorme el
reconocimiento de caras, la transcripción de voz y la traducción automática.

### Cuarta etapa: la IA generativa (2022)

Hasta entonces, la mayoría de los sistemas reconocían o clasificaban: decían qué había en una foto o
si un correo era _spam_. En 2017, un equipo de investigadores presentó una nueva arquitectura de red
neuronal, el _[Transformer](../../glosario.md#t)_, muy eficaz para trabajar con texto. Sobre ella se construyeron modelos
entrenados con enormes cantidades de texto, capaces de escribir textos nuevos.

A finales de 2022, el lanzamiento de ChatGPT puso estos modelos al alcance de cualquiera, y ese
mismo año se popularizaron también los generadores de imágenes a partir de una descripción. Es la
**[IA generativa](../../glosario.md#i)**: sistemas que crean contenido nuevo, como texto, imágenes, música o código, en
lugar de limitarse a clasificar el que ya existe.

### La línea temporal

| Año          | Hito                                                                                     |
| ------------ | ---------------------------------------------------------------------------------------- |
| 1950         | Turing se pregunta si una máquina puede pensar y propone una prueba                      |
| 1956         | La reunión de Dartmouth da nombre a la inteligencia artificial                           |
| 1966         | ELIZA, el primer chatbot, conversa siguiendo reglas                                      |
| Años 70 y 80 | Auge de los sistemas expertos, basados en reglas, y dos inviernos de la IA               |
| Años 90      | Se populariza el aprendizaje automático: aprender patrones a partir de datos             |
| 2012         | Una red neuronal profunda gana un concurso de imágenes y despega el aprendizaje profundo |
| 2017         | Se presenta la arquitectura _Transformer_                                                |
| 2022         | ChatGPT y los generadores de imágenes popularizan la IA generativa                       |

Fíjate en que cada etapa no sustituye a la anterior, sino que se suma a ella. Las reglas siguen
existiendo, y la IA generativa es un tipo de aprendizaje profundo, que a su vez es un tipo de
aprendizaje automático. Cómo encajan unos tipos dentro de otros es justo lo que verás en la lección
siguiente.

## Ejemplos

### En el proyecto conductor

Imagina que quieres que una máquina reconozca criaturas de _El Bestiario_. En cada etapa lo harías
de una forma distinta:

| Etapa                  | Cómo lo harías                                                                                                                                   |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Reglas                 | Escribes reglas: "si tiene muchas cabezas y vive en una ciénaga, es una hidra". Funciona hasta que aparece una criatura que ninguna regla prevé. |
| Aprendizaje automático | Le das cientos de fichas de criaturas ya clasificadas, con sus atributos, y aprende a clasificar fichas nuevas.                                  |
| Aprendizaje profundo   | Le das miles de ilustraciones de criaturas y aprende a reconocerlas directamente en una imagen.                                                  |
| IA generativa          | Le pides que describa una criatura nueva para una región, y la escribe.                                                                          |

### En el mundo real

Los traductores automáticos han pasado por las mismas etapas. Los primeros usaban diccionarios y
reglas gramaticales escritas a mano, y producían traducciones rígidas. Después aprendieron de
millones de textos ya traducidos, y mejoraron mucho. Hoy los modelos generativos traducen teniendo
en cuenta el contexto de todo el texto, y pueden adaptar el tono o explicar su traducción.

### Contraejemplo: las reglas no han desaparecido

Que la IA generativa sea la más visible no significa que siempre sea la mejor opción. Las reglas
siguen siendo la solución adecuada cuando el criterio está claro y debe cumplirse siempre igual:
"si el pedido supera los 500 euros, pide una segunda aprobación". Un sistema que aprende de los
datos podría equivocarse de vez en cuando, y en ese caso no te lo puedes permitir.

## Resumen

- La IA nació como campo en los años 50, con la idea de que pensar es manipular símbolos siguiendo
  reglas.
- Los sistemas basados en reglas funcionan en tareas acotadas, pero alguien tiene que escribir cada
  regla.
- El aprendizaje automático, popular desde los años 90, aprende los patrones a partir de ejemplos.
- El aprendizaje profundo, desde 2012, usa redes neuronales de muchas capas y mucho cálculo.
- La IA generativa, popular desde 2022, crea contenido nuevo y es la última etapa de esa misma
  historia, no algo surgido de la nada.

## Siguiente lección

[Tipos de IA](03-tipos-de-ia.md)
