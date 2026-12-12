---
id: 01-02-10
titulo: 'El análisis de archivos en los chatbots de hoy'
parte: 01
modulo: 02
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-02-09]
volatilidad: volatil
revisado: 2026-12
---

# El análisis de archivos en los chatbots de hoy

## Qué vas a aprender

- Qué archivos admiten varios *chatbots* actuales y con qué límites.
- Cuáles analizan datos ejecutando código y en qué planes.
- Qué límite te vas a encontrar antes con una cuenta gratuita.

## La idea clave

Todos los grandes *chatbots* leen documentos e imágenes, también en el plan gratuito. Las
diferencias están en los límites, sobre todo el número de archivos al día en los planes gratuitos, y
en el análisis de datos con código, que no todos ofrecen gratis.

## Explicación

Esta lección es de tipo herramienta: los nombres, los menús y los límites cambian cada pocos meses.
Los datos están comprobados en la ayuda oficial de cada producto en la fecha de `revisado`, y si algo
no coincide con lo que ves, manda la ayuda oficial. Qué hace un *chatbot* con un archivo y cómo
pedirle bien lo tienes en la lección [Análisis de archivos](09-analisis-de-archivos.md).

### Los archivos en cuatro chatbots

Los nombres de los botones están tomados de la interfaz en inglés. Si usas el *chatbot* en
castellano, aparecen traducidos.

| *Chatbot*          | Nombre de la función                         | Dónde está                                        | Plan                                                                                        | Límites principales                                                                                                   |
| ------------------ | -------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| ChatGPT (OpenAI)   | Subir archivos ("Add photos & files")        | Botón "+" > "Add photos & files"                  | Documentos, hojas de cálculo e imágenes en todos los planes. El audio, solo de pago          | En el gratuito, 3 archivos al día. Documentos de hasta 512 MB, hojas de cálculo de unos 50 MB e imágenes de 20 MB     |
| Claude (Anthropic) | Subir archivos ("Add files or photos")       | Botón "+", abajo a la izquierda > "Add files or photos" | La ayuda no distingue entre planes                                                     | Hasta 20 archivos por conversación y 500 MB por archivo. PDF de hasta 1.000 páginas, con análisis visual de 100       |
| Gemini (Google)    | Subir archivos ("Add files")                 | Botón "Add files" > "Upload Files"                | Todos los planes; los de pago, con límites más altos                                        | Hasta 10 archivos por mensaje y 100 MB por archivo. Contexto de unos 32.000 *[tokens](../../glosario.md#t)* sin plan de pago                  |
| Vibe (Mistral AI)  | Subir archivos ("Upload Files")              | Arrastrar el archivo, o botón "+" > "Upload Files" | Todos los planes, con límites de uso según el plan                                          | Admite documentos, hojas de cálculo, imágenes, código, correos y audio. Sin límites de tamaño publicados             |

No hay esquema de pantalla: los cuatro usan el botón de adjuntar que ya conoces del Módulo 1, y la
columna "Dónde está" basta.

### Quién analiza datos con código

Es la diferencia que más importa si trabajas con hojas de cálculo:

- **ChatGPT** tiene análisis de datos ("Data analysis"): ejecuta Python en un entorno aislado, sin
  acceso a internet, y devuelve tablas y gráficos, algunos interactivos. Está en el plan gratuito,
  con un límite de uso propio.
- **Claude** necesita tener activada la ejecución de código y creación de archivos ("code execution
  and file creation") en los ajustes para leer archivos XLSX.
- **Gemini** puede hacer gráficos a partir de una hoja de cálculo adjunta. Su ayuda no describe si
  ejecuta código para hacerlo.
- **Vibe** tiene un intérprete de código ("Code Interpreter") que, según su documentación, solo está
  en los planes de pago.

Si tu *chatbot* no ejecuta código, usa sus resúmenes de datos solo como orientación y haz las
cuentas en una hoja de cálculo.

### Ayuda oficial

Para el detalle de cada menú, consulta la ayuda de cada producto:

- [Uploading files to ChatGPT](https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt) y
  [Data analysis with ChatGPT](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt), de OpenAI.
- [Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude), de Anthropic.
- [Subir archivos a Gemini](https://support.google.com/gemini/answer/14903178), de Google.
- [Files and Canvas](https://docs.mistral.ai/vibe/work/web/files-and-canvas), de Mistral AI.

## Ejemplos

### En el proyecto conductor

El canon de _El Bestiario_ es un documento corto en Markdown, uno de los formatos que admiten los
cuatro. Con la cuenta gratuita de ChatGPT, subirlo gasta uno de tus tres archivos del día; si vas a
hacer varias preguntas, mejor súbelo una vez a un proyecto, como verás en la práctica.

### En el mundo real

Una técnica de un ayuntamiento sube a ChatGPT la hoja de cálculo de inscripciones a las actividades
de verano y pide las plazas ocupadas por actividad y un gráfico de barras. El análisis de datos
ejecuta Python y devuelve la tabla. Ella abre el código para comprobar que ha contado bien las bajas.

### Contraejemplo o caso límite

Alguien con la cuenta gratuita de ChatGPT sube por la mañana tres borradores de un informe para
compararlos. Por la tarde quiere subir la versión final y no puede: ha gastado los tres archivos del
día. Pegar el texto en la conversación o usar otro *chatbot* habría sido la salida.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de ChatGPT, que analiza datos con código.

1. Crea una hoja de cálculo pequeña con dos columnas, por ejemplo mes y gasto, y unas doce filas
   inventadas.
2. Súbela y pide "la media de gasto, el mes con más gasto y un gráfico de barras".
3. Comprueba que ha ejecutado código, abre el código y compara el resultado con el que te da tu hoja
   de cálculo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para analizar datos, elige un *chatbot* que ejecute código en tu plan: en el gratuito, ChatGPT.
- Para documentos largos, mira los límites de páginas y de tamaño de tu *chatbot*.
- Si vas a consultar el mismo archivo muchas veces, súbelo a un proyecto en lugar de adjuntarlo en
  cada conversación.

**Cuándo no:**

- No gastes el límite diario de archivos del plan gratuito en textos que puedes pegar.
- No subas datos personales o confidenciales sin comprobar la política del servicio y de tu empresa.

## Resumen

- ChatGPT, Claude, Gemini y Vibe leen documentos e imágenes, también gratis.
- El límite que antes notarás en ChatGPT gratuito son los tres archivos al día.
- ChatGPT analiza datos con código en el plan gratuito; Vibe, solo en los de pago.
- Si el *chatbot* no ejecuta código, haz las cuentas en una hoja de cálculo.

## Siguiente lección

[Investigación profunda](11-investigacion-profunda.md)
