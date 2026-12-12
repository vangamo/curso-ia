---
id: 01-02-13
titulo: 'Espacios de edición'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Espacios de edición

## Qué vas a aprender

- Qué problema resuelven los espacios de edición junto a la conversación.
- Cómo se trabaja en ellos: pedir cambios, editar a mano y ver el resultado.
- Qué se puede crear en ellos y cuándo compensa usarlos.

## La idea clave

Un **[espacio de edición](../../glosario.md#e)** es un panel junto a la conversación donde vive el
documento, el programa o la pequeña aplicación que estás haciendo con el *chatbot*. La conversación
sirve para pedir; el panel, para ver y editar el resultado, que se va actualizando en lugar de
repetirse en cada respuesta.

## Explicación

### El problema: el resultado se pierde en la conversación

Imagina que redactas una carta con un *chatbot*. Pides un borrador, luego "más corto", luego "cambia
el segundo párrafo", luego "más formal". Al final tienes cuatro versiones repartidas por la
conversación y tienes que buscar la última, copiarla y comprobar que no se ha perdido ningún cambio
por el camino. Si además quieres corregir tú una palabra, tienes que copiarla a otro sitio o pedirle
al *chatbot* que lo haga.

Con un programa o una página web es peor: el *chatbot* te da el código, pero para ver si funciona
tienes que copiarlo y ejecutarlo en otro lugar.

### Cómo funciona visto desde fuera

Un espacio de edición separa las dos cosas:

- **La conversación**, a un lado, donde pides y comentas.
- **El resultado**, en un panel al otro lado, donde hay una sola versión viva del documento o del
  programa.

Y permite trabajar sobre él de tres formas:

1. **Pidiendo cambios en la conversación.** "Haz el tono más cercano" y el panel se actualiza.
2. **Pidiendo cambios sobre una parte.** Seleccionas un párrafo o una línea y pides algo solo para
   esa parte.
3. **Editando tú directamente**, como en cualquier editor de textos.

Muchos guardan las versiones anteriores, para volver atrás si un cambio no te gusta. Y si el
resultado es código, como una página web o una pequeña aplicación, el panel la ejecuta y te deja
verla y usarla sin salir del *chatbot*.

### Cada producto lo llama de una forma

Es una de las funciones con más nombres distintos. Unos la llaman
**[artefactos](../../glosario.md#a)** (*artifacts*), otros **[lienzo](../../glosario.md#l)**
(*canvas*) y otros la integran en bloques de texto que se abren en un editor. Los nombres y las
posibilidades cambian a menudo; lo estable es la idea: un resultado vivo junto a la conversación. En
la lección siguiente verás cómo se llama en cada *chatbot*.

### Qué se puede crear

Depende del producto, pero lo habitual es:

| Tipo de resultado          | Ejemplo                                                        |
| -------------------------- | -------------------------------------------------------------- |
| Documento                  | Una carta, un informe, una entrada de blog                     |
| Código                     | Un programa corto, una fórmula, una consulta                   |
| Página o aplicación sencilla | Una calculadora, un cuestionario, una página de presentación |
| Diagrama o gráfico         | Un esquema de un proceso, un gráfico a partir de una tabla     |
| Presentación               | Unas diapositivas para una reunión                             |

Lo que haces ahí se puede descargar, exportar a otros formatos o, en algunos productos, compartir
con un enlace para que otras personas lo vean o lo usen.

### Lo que conviene saber antes de compartir

Una aplicación hecha en un espacio de edición es código escrito por el modelo. Para un uso personal
o para enseñar una idea, sobra. Para algo que vayan a usar otras personas con sus datos, conviene que
alguien que sepa la revise: puede tener errores que no se ven a simple vista. Y un enlace público lo
puede abrir cualquiera que lo tenga.

## Ejemplos

### En el proyecto conductor

Con el canon de _El Bestiario_ en la conversación, pide "un cuestionario interactivo de diez
preguntas para adivinar la región de cada criatura". El espacio de edición crea la pequeña
aplicación y puedes jugar con ella al momento. Si una pregunta está mal, la seleccionas y pides que
la corrija, sin rehacer todo.

### En el mundo real

Una responsable de comunicación redacta con un *chatbot* la nota de prensa de un evento. Trabaja
sobre el documento en el panel: pide un titular más corto, selecciona la cita del director y pide
otra versión, y corrige ella misma el nombre de un patrocinador. Al terminar, exporta el documento
al procesador de textos de su empresa.

### Contraejemplo o caso límite

Alguien pide al *chatbot* una herramienta para calcular las nóminas de su empresa en un espacio de
edición, la comparte con el equipo y la empiezan a usar. Semanas después descubren que redondeaba mal
una retención. Una herramienta hecha en minutos sirve para probar una idea, no para sustituir sin
revisión un cálculo con consecuencias.

## Pruébalo

Calcula unos 5 minutos. Funciona con el plan gratuito de la mayoría de los *chatbots*: en la lección
siguiente sabrás dónde está en cada uno.

1. Pide a un *chatbot* "una carta para pedir un día libre a mi responsable, en un documento que pueda
   editar".
2. Si se abre un panel junto a la conversación, selecciona una frase y pide que la cambie.
3. Corrige tú una palabra directamente en el panel.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para textos o programas que vas a pulir en varias rondas.
- Para ver funcionar al momento una página, un diagrama o una pequeña aplicación.
- Cuando quieres mezclar cambios pedidos al *chatbot* y cambios hechos por ti.

**Cuándo no:**

- Para respuestas cortas que no vas a editar: la conversación basta.
- Para herramientas que van a usar otras personas con datos reales, sin una revisión.
- Para documentos que deben quedarse en los sistemas de tu empresa: expórtalos y trabaja allí.

## Resumen

- Un espacio de edición es un panel junto a la conversación con una única versión viva del resultado.
- Puedes pedir cambios, pedirlos solo para una parte o editar tú directamente.
- Cada producto lo llama de una forma, como artefactos o lienzo.
- Sirve para documentos, código, aplicaciones sencillas, diagramas y presentaciones.
- Lo que crea es código del modelo: revísalo antes de que otros lo usen con datos reales.

## Siguiente lección

[Los espacios de edición en los chatbots de hoy](14-los-espacios-de-edicion-en-los-chatbots-de-hoy.md)
