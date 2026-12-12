---
id: 01-02-16
titulo: 'La generación de imágenes en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-15]
volatilidad: volatil
revisado: 2026-12
---

# La generación de imágenes en los chatbots de hoy

## Qué vas a aprender

- Qué *chatbots* actuales generan imágenes, cómo se llama la función y dónde está.
- Qué límites tienen en el plan gratuito y cómo se editan las imágenes.
- Cómo comprobar si una imagen la ha generado una IA.

## La idea clave

ChatGPT y Gemini generan y editan imágenes también en el plan gratuito, con límites de uso. Vibe las
genera con un proveedor externo. Claude no genera imágenes: hace diagramas y gráficos con código. Si
necesitas imágenes, el *chatbot* que usas para todo lo demás puede no servirte.

## Explicación

Esta lección es de tipo herramienta: los nombres, los modelos y los límites cambian cada pocos meses.
Los datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo
no coincide con lo que ves, manda la ayuda oficial. Qué es la generación de imágenes y cómo describir
lo que quieres lo tienes en la lección [Generación de imágenes](15-generacion-de-imagenes.md).

### Las imágenes en cuatro chatbots

Los nombres de los botones están tomados de la interfaz en inglés. Si usas el *chatbot* en
castellano, aparecen traducidos.

| *Chatbot*          | Nombre de la función                         | Dónde está                                                              | Plan                                                                     | Límites principales                                                                                                   |
| ------------------ | -------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)   | Imágenes ("ChatGPT Images")                  | Pidiéndolo en la conversación, o "Images" en la barra lateral           | Todos los planes, en los países donde está disponible                    | Límite propio de imágenes en el gratuito, que se renueva; la ayuda no da cifras                                         |
| Claude (Anthropic) | No genera imágenes                           | Hace diagramas, gráficos y visualizaciones con HTML y SVG               | No aplica                                                                | Sí analiza las imágenes que le subes                                                                                  |
| Gemini (Google)    | Imágenes (modelo "Nano Banana")              | "Images" en la barra lateral, o pidiéndolo en la conversación           | Todos los planes; los de pago, con más uso y más resolución              | Hasta 4 imágenes por petición sin plan de pago. Editar exige ser mayor de 18 años. Marca de agua invisible SynthID     |
| Vibe (Mistral AI)  | Generar imágenes ("Image generation")        | Botón "+" o "/" > "Tools" > "Image generation"                          | La ayuda no distingue entre planes; remite a la página de precios        | Límite diario según el plan. Las genera un proveedor externo, que añade su propia marca                                |

No hay esquema de pantalla: en los cuatro basta con pedirlo en la conversación o activar la función
desde un menú, y la columna "Dónde está" basta.

### Editar

- **ChatGPT** permite editar una imagen generada o subida. Sobre la imagen hay herramientas para
  comentar una zona ("Comment"), cambiar el tamaño ("Resize") o, en el móvil, editarla ("Edit").
- **Gemini** tiene un editor con herramientas para describir el cambio, cambiar el estilo
  ("Restyle"), seleccionar una zona ("Select"), cambiar el tamaño y borrar ("Erase").
- **Vibe** edita con un mensaje en la misma conversación o subiendo una imagen a una nueva.

### Comprobar si una imagen es de IA

- **Gemini** añade a sus imágenes una marca de agua invisible, SynthID, y credenciales de contenido
  (*Content Credentials*, del estándar C2PA). Puedes subir una imagen a Gemini y preguntarle si la
  ha creado una IA de Google, con un límite de unas diez comprobaciones al día.
- **Vibe** no añade credenciales a las imágenes generadas, aunque sí a lo que exporta de su lienzo;
  el proveedor externo pone su propia marca.
- **ChatGPT**: la ayuda consultada no describe marcas de agua ni credenciales.

Una marca invisible solo sirve si alguien la busca, y no todas las herramientas la leen. Que una
imagen no tenga marca no demuestra que sea real.

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt), de OpenAI.
- [Can Claude produce images?](https://support.claude.com/en/articles/9002504-can-claude-produce-images), de Anthropic.
- [Generar y editar imágenes con Gemini](https://support.google.com/gemini/answer/14286560) y
  [comprobar si una imagen es de IA](https://support.google.com/gemini/answer/16722517), de Google.
- [Image generation](https://docs.mistral.ai/vibe/work/web/image-generation), de Mistral AI.

## Ejemplos

### En el proyecto conductor

Genera en Gemini, con el plan gratuito, cuatro versiones del trasgu en la misma petición y elige la
que mejor encaje con el canon de _El Bestiario_. Después pide un cambio de estilo de la elegida con
"Restyle" para probar otro aspecto.

### En el mundo real

Una persona que trabaja con Claude para redactar informes necesita una ilustración para la portada.
Claude le hace un diagrama del proceso, pero no una ilustración. Genera la portada en ChatGPT y sigue
con el informe en Claude.

### Contraejemplo o caso límite

Alguien recibe en un grupo de mensajería una foto llamativa y la sube a Gemini para comprobar si es
de IA. Gemini responde que no encuentra su marca de agua. Eso solo significa que no la generó una IA
de Google: pudo hacerla otra herramienta. La comprobación descarta un origen, no confirma que la foto
sea real.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de ChatGPT o de Gemini.

1. Genera una imagen con la descripción completa que escribiste en la lección anterior.
2. Edítala con las herramientas del producto: cambia una zona, el estilo o el tamaño.
3. Si usas Gemini, súbele la imagen en una conversación nueva y pregúntale si la ha generado una IA.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para generar y editar imágenes con un plan gratuito, ChatGPT o Gemini.
- Si te importa poder demostrar después que una imagen es generada, Gemini añade marca invisible y
  credenciales de contenido.
- Para diagramas y gráficos exactos, Claude, que los hace con código en lugar de dibujarlos.

**Cuándo no:**

- No busques en Claude una ilustración o una foto: no las genera.
- No te fíes de que la ausencia de marca demuestre que una imagen es real.

## Resumen

- ChatGPT y Gemini generan y editan imágenes también gratis; Vibe, con un proveedor externo.
- Claude no genera imágenes, pero hace diagramas y gráficos con código.
- Gemini marca sus imágenes con SynthID y C2PA y permite comprobarlas.
- La ausencia de marca no prueba que una imagen sea real.

## Siguiente lección

[Voz e imagen: conversar más allá del texto](17-voz-e-imagen-conversar-mas-alla-del-texto.md)
