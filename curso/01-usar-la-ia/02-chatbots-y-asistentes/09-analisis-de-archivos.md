---
id: 01-02-09
titulo: 'Análisis de archivos'
parte: 01
modulo: 02
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Análisis de archivos

## Qué vas a aprender

- Qué puede hacer un *chatbot* con un documento, una imagen o una hoja de cálculo que le adjuntas.
- Por qué un texto y una tabla de datos se tratan de forma distinta.
- Qué conviene subir, qué no y cómo pedir resultados fiables.

## La idea clave

Cuando adjuntas un archivo, el *chatbot* lo convierte en algo que el modelo puede leer y lo añade
al contexto. Con textos, lee y resume. Con datos, los mejores *chatbots* no calculan "de cabeza":
escriben y ejecutan un pequeño programa, y así las cuentas salen bien.

## Explicación

Cómo adjuntar un archivo lo tienes en la lección
[Si nunca has usado un chatbot...](../01-que-es-la-ia-hoy/00-si-nunca-has-usado-un-chatbot.md) del
Módulo 1. Aquí vemos qué pasa después y cómo sacarle partido.

### El problema: tu información no está en el modelo

El modelo no conoce tu contrato, tu informe ni las ventas de tu tienda. Hasta ahora, la forma de
dárselos era copiar y pegar, lo que funciona con un párrafo pero no con un PDF de cuarenta páginas,
una foto de una factura o una hoja de cálculo con miles de filas. El
**[análisis de archivos](../../glosario.md#a)** resuelve eso: subes el archivo tal cual y el *chatbot* se encarga de
convertirlo.

### Tres tipos de archivo, tres tratamientos

Visto desde fuera, el *chatbot* trata cada tipo de archivo de forma distinta:

| Tipo de archivo                     | Qué hace el *chatbot*                                                           | Para qué sirve                                         |
| ----------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Texto: PDF, documentos, presentaciones | Extrae el texto, y a veces las imágenes de las páginas, y lo pone en el contexto | Resumir, buscar algo, comparar versiones, extraer datos |
| Imagen: fotos, capturas, escaneos   | La "mira" con un modelo capaz de entender imágenes                              | Describir, leer el texto de una foto, interpretar un gráfico |
| Datos: hojas de cálculo, CSV        | Escribe un pequeño programa que lee la tabla y lo ejecuta                       | Calcular, filtrar, agrupar y hacer gráficos             |

La tercera fila es la importante. Un modelo de lenguaje predice texto: si le das mil filas de ventas
y le pides la suma, puede inventarse una cifra que suena bien. Por eso los *chatbots* que analizan
datos generan un programa, lo ejecutan en un entorno aislado y te dan el resultado del programa, no
el del modelo. Cuando un *chatbot* lo hace, suele mostrar el código o un aviso de que está
"analizando". Si no lo hace, desconfía de las cuentas.

### Los límites que conviene conocer

- **Lo que no cabe, no se lee entero.** Un documento muy largo puede no caber en la
  [ventana de contexto](../01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md). Entonces el *chatbot*
  lee solo partes y puede perderse lo que buscas. Si sabes dónde está, díselo: "en el apartado 4".
- **Las tablas dentro de un PDF se leen peor que en una hoja de cálculo.** Si tienes los datos en
  Excel, sube el Excel.
- **Las imágenes se interpretan, no se miden.** El *chatbot* puede leer el texto de una foto, pero
  puede equivocarse con una cifra borrosa o con un gráfico sin escala.
- **Cada producto pone límites** de tamaño, de número de archivos y de usos al día, más estrictos en
  los planes gratuitos.

### Cómo pedir bien

- **Di qué buscas y en qué formato.** "Resume este contrato" da un resumen genérico. "Dime las
  cláusulas de penalización y el plazo de preaviso, con el número de cláusula" da algo comprobable.
- **Pide que cite.** Que indique la página, el apartado o la fila de donde sale cada dato. Así
  puedes ir a comprobarlo.
- **En los datos, pide el cálculo, no la opinión.** "Calcula la media por mes y hazme un gráfico"
  lleva al *chatbot* a ejecutar código.

### Antes de subir nada

Subir un archivo es lo mismo que pegar su contenido en la conversación: sale de tu ordenador y queda
en el servicio. Un contrato con datos de clientes, una nómina o un historial médico no deberían
subirse sin comprobar qué permite tu empresa y la política del servicio. Cómo protegerte y qué dice
la ley lo verás en el [Módulo 6](../06-uso-responsable/01-que-no-compartir-con-un-asistente.md).

## Ejemplos

### En el proyecto conductor

Sube el [canon de _El Bestiario_](../../../proyectos/el-bestiario/README.md) y pide "una tabla con
todas las criaturas, su región y su tradición de origen". El *chatbot* lee el documento y lo
reorganiza. Si le pides "¿cuántas criaturas hay por región?", es una cuenta: comprueba que la tabla
y la suma coinciden.

### En el mundo real

Un responsable de una pequeña tienda sube la hoja de cálculo de ventas del año y pide "las ventas
por mes y por categoría, y un gráfico de líneas". El *chatbot* escribe un programa, lo ejecuta y
devuelve la tabla y el gráfico. Él abre el código que ha usado para ver qué columnas ha sumado.

### Contraejemplo o caso límite

Alguien fotografía con el móvil un extracto bancario arrugado y pide el total de gastos. El
*chatbot* lee mal dos cifras y la suma sale mal, aunque el cálculo es correcto. El error no está en
la cuenta, sino en la lectura de la imagen. Con el extracto en PDF o en hoja de cálculo no habría
pasado.

## Pruébalo

Calcula unos 10 minutos. Funciona con el plan gratuito de cualquier *chatbot* que admita archivos.

1. Sube un PDF que conozcas bien, por ejemplo unas instrucciones o un folleto, y pide tres datos
   concretos con la página de donde salen. Comprueba si acierta.
2. Si tienes una hoja de cálculo sin datos personales, súbela y pide una suma o una media. Fíjate en
   si el *chatbot* ejecuta código o responde directamente.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Para leer, resumir o extraer datos de documentos largos que conoces lo bastante para comprobar.
- Para calcular y hacer gráficos con hojas de cálculo, siempre que el *chatbot* ejecute código.
- Para leer el texto de una imagen bien hecha, como una captura o un escaneo nítido.

**Cuándo no:**

- Con documentos que tienen datos personales o confidenciales que no debes sacar de tu empresa.
- Para cálculos si el *chatbot* no ejecuta código: usa una hoja de cálculo.
- Cuando necesitas que lea todo un documento enorme sin dejarse nada: divídelo o indica dónde buscar.

## Resumen

- Al adjuntar un archivo, el *chatbot* lo convierte y lo añade al contexto.
- Los textos se leen, las imágenes se interpretan y los datos se analizan con un programa.
- Los documentos muy largos no siempre se leen enteros; di dónde buscar y pide que cite.
- Subir un archivo es compartirlo con el servicio: piensa antes qué contiene.

## Siguiente lección

[El análisis de archivos en los chatbots de hoy](10-el-analisis-de-archivos-en-los-chatbots-de-hoy.md)
