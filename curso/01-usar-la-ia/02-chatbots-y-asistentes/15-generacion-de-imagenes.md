---
id: 01-02-15
titulo: 'Generación de imágenes'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Generación de imágenes

## Qué vas a aprender

- Qué puedes pedir a un *chatbot* que genere o edite imágenes, y qué le cuesta.
- Cómo describir una imagen para acercarte a lo que quieres.
- Qué cuidados hacen falta con las imágenes generadas: marcas de agua, engaños y derechos.

## La idea clave

La **[generación de imágenes](../../glosario.md#g)** crea una imagen nueva a partir de una
descripción en texto, o modifica una que ya tienes. Es rápida y versátil para ilustrar y
bocetar, pero no copia la realidad: inventa una imagen plausible, con sus propios errores.

## Explicación

### Qué problema resuelve

Antes, si necesitabas una imagen para una presentación, una invitación o una idea que querías
enseñar, tenías tres opciones: buscar en bancos de imágenes, dibujarla o encargarla. Un *chatbot*
con generación de imágenes añade una cuarta: describirla. "Un mapa antiguo de un archipiélago con
siete islas, estilo pergamino" y, en unos segundos, tienes una propuesta.

Desde fuera, funciona igual que el resto del *chatbot*: escribes, recibes un resultado y lo vas
ajustando en la conversación. Cómo lo hace por dentro un modelo que genera imágenes es tema de la
[Parte V](../../05-ia-generativa/06-multimodalidad-generacion/README.md) del curso. Aquí nos quedamos
en el uso.

### Generar y editar

Los *chatbots* ofrecen dos operaciones:

- **Generar** una imagen desde cero a partir de un texto.
- **Editar** una imagen: la que acaba de generar o una que subes tú. "Cambia el fondo por una
  playa", "quita la persona de la derecha", "hazla en blanco y negro". Algunos productos permiten
  marcar la zona que quieres cambiar.

La edición es lo que más ha mejorado: ya no hace falta empezar de cero cada vez que algo no te gusta.

### Cómo describir lo que quieres

Una descripción útil responde, más o menos en este orden, a cinco preguntas:

1. **Qué aparece.** "Un faro en un acantilado."
2. **Cómo es la escena.** "Al anochecer, con tormenta."
3. **Qué estilo tiene.** "Acuarela", "fotografía", "ilustración plana", "grabado antiguo".
4. **Cómo está encuadrada.** "Plano general, vista desde el mar."
5. **Para qué es.** "Portada de un libro, formato vertical, sin texto."

Si el resultado no encaja, cambia una cosa cada vez: así sabes qué ha funcionado.

### Lo que todavía les cuesta

Las imágenes generadas fallan en cosas que una persona haría bien sin pensarlo:

- **Texto dentro de la imagen.** Ha mejorado mucho, pero un cartel largo o un nombre poco común aún
  salen con letras cambiadas.
- **Cantidades y posiciones exactas.** "Siete islas" puede dar seis u ocho; "la taza a la izquierda
  del libro" puede salir al revés.
- **Coherencia entre imágenes.** El mismo personaje en varias escenas tiende a cambiar de cara o de
  ropa.
- **Datos reales.** Un mapa, un gráfico o un esquema técnico parecen correctos y pueden no serlo. Si
  la información importa, no la saques de una imagen generada.

### Marcas de agua, engaños y derechos

Una imagen generada puede parecer una fotografía. Por eso algunos productos le añaden una
**[marca de agua](../../glosario.md#m)**, visible o invisible, o metadatos que indican que la ha
creado una IA. Sirven para comprobar el origen, pero no siempre están, y se pueden perder al editar o
recortar.

Que sea fácil no la hace inocente. Una imagen realista de una persona real haciendo algo que no hizo
es un *[deepfake](../../glosario.md#d)*, y puede hacer daño aunque se haga en broma. Y si pides
"en el estilo de" un artista vivo o un personaje de una saga conocida, entras en terreno de
propiedad intelectual. Qué está permitido y qué no lo verás en el
[Módulo 6](../06-uso-responsable/06-propiedad-intelectual-del-contenido-generado.md). Como regla práctica: no generes imágenes realistas de
personas reales ni copies obras o personajes protegidos.

## Ejemplos

### En el proyecto conductor

Pide "una ilustración del trasgu, un duende doméstico y travieso del folclore asturiano, desordenando
de noche la cocina de una casa de piedra, estilo grabado antiguo". Es una criatura de dominio público y la imagen es nueva,
así que puede servir para tu versión de _El Bestiario_. Comprueba que el resultado se parece a la
descripción del [canon](../../../proyectos/el-bestiario/README.md), no a lo que el modelo suele
asociar con "duende".

### En el mundo real

Una profesora de primaria necesita una imagen para explicar el ciclo del agua. Genera una ilustración
sencilla y colorida, y añade ella las etiquetas con un editor de imágenes, porque sabe que el texto
generado puede salir mal y en una lámina de clase no puede haber errores.

### Contraejemplo o caso límite

Una pequeña empresa genera una "foto" de su equipo trabajando en la oficina para su web, con
personas que no existen. Un cliente que visita la oficina descubre que no se parece en nada. La
imagen no infringe nada, pero engaña sobre algo que el cliente toma como real.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de los *chatbots* que generan imágenes; en la
lección siguiente sabrás cuáles son.

1. Genera una imagen con una descripción de una sola línea.
2. Rehazla respondiendo a las cinco preguntas: qué aparece, escena, estilo, encuadre y para qué es.
3. Pide un cambio de edición sobre la segunda: un color, un objeto, el fondo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para ilustrar presentaciones, entradas de blog o materiales internos.
- Para bocetar una idea antes de encargarla a una persona que diseña.
- Para editar rápido una imagen propia: fondo, color, recorte.

**Cuándo no:**

- Para mostrar datos o información técnica que tiene que ser exacta.
- Para imágenes realistas de personas reales o que se presenten como fotografías de hechos reales.
- Para copiar el estilo de un artista vivo o personajes protegidos.

## Resumen

- La generación de imágenes crea o edita imágenes a partir de una descripción.
- Describe qué aparece, la escena, el estilo, el encuadre y para qué es; cambia una cosa cada vez.
- Le cuestan el texto, las cantidades exactas, la coherencia entre imágenes y los datos reales.
- Algunas imágenes llevan marcas de agua, pero no siempre. No generes engaños ni copies obras
  protegidas.

## Siguiente lección

[La generación de imágenes en los chatbots de hoy](16-la-generacion-de-imagenes-en-los-chatbots-de-hoy.md)
