---
id: 02-03-09
titulo: "Notebooks frente a scripts"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-08, 02-01-18]
volatilidad: estable
revisado: 2026-12
---

# Notebooks frente a scripts

## Qué vas a aprender

- Qué es un *notebook* de Jupyter y cómo funcionan sus celdas.
- Qué es el estado oculto y por qué hace que un *notebook* dé resultados que no puedes repetir.
- Cuándo explorar en un *notebook* y cuándo pasar a un script con pruebas.

## La idea clave

Un ***[notebook](../../glosario.md#n)*** mezcla código, resultados y texto en **celdas** que ejecutas una a una, en el orden
que quieras. Es ideal para explorar datos: pruebas algo, ves el resultado al momento y lo ajustas. Pero
ese orden libre crea **estado oculto**: el resultado depende de qué celdas ejecutaste antes, y no de lo
que se lee de arriba abajo. Cuando sabes qué quieres hacer, pásalo a un **script** con pruebas, que se
ejecuta siempre igual.

## Explicación

### Tres formas de ejecutar Python

En la lección
[Qué es programar y por qué Python](../01-python-para-ia/01-que-es-programar-y-por-que-python.md)
viste dos: un **script**, un fichero `.py` que se ejecuta entero de principio a fin, y la **consola
interactiva**, con `>>>`, donde escribes una instrucción y ves el resultado. El *notebook* está a medio
camino: un documento con celdas de código que se ejecutan por separado, como en la consola, pero que se
guardan con sus resultados, como un fichero.

El formato más extendido es el de **Jupyter**, con la extensión `.ipynb`. Lo abren JupyterLab, VS Code,
PyCharm y muchos servicios en la nube, como Google Colab. Muchos tutoriales de IA y de ciencia de datos
se publican como *notebooks*.

### Celdas y núcleo

Un *notebook* tiene dos tipos de celdas:

- **Celdas de código**, que se ejecutan con Mayús + Intro. Su resultado aparece justo debajo: un
  número, una tabla de pandas o un gráfico.
- **Celdas de texto**, escritas en Markdown, para explicar qué se hace y por qué.

Detrás del *notebook* hay un **núcleo** (*kernel*): un proceso de Python que se queda abierto mientras
trabajas. Cada celda que ejecutas se envía a ese proceso, y las variables que crea se quedan en su
memoria para las celdas siguientes. El número entre corchetes junto a cada celda, como `[3]`, indica el
orden en que se ejecutó.

El proyecto del curso ya incluye Jupyter entre sus herramientas de desarrollo. Desde `codigo/`:

```bash
uv run jupyter lab
```

Se abre JupyterLab en el navegador, con el Python del curso. Para cerrarlo, Ctrl + C en la terminal. En
VS Code no hace falta: crea un fichero con extensión `.ipynb` y el editor lo abre como *notebook*. Te
pedirá elegir un núcleo: elige el entorno `.venv`.

### El problema del estado oculto

Imagina un *notebook* sobre el canon con tres celdas:

```python
# [1]
cards = read_cards()

# [2]
hostile = [c for c in cards if c["tradicion"]["comportamiento"] == "hostil"]
len(hostile)

# [3]
cards = [c for c in cards if c["region"] == "islas-aureas"]
```

Ejecutas la 1 y la 2: 10 criaturas hostiles. Luego ejecutas la 3, que deja en `cards` solo las cuatro
de las Islas Áureas. Si vuelves a ejecutar la celda 2, ahora dice 4. El *notebook* muestra el código de
arriba abajo, pero el resultado de la celda 2 depende de si la 3 se ejecutó antes, algo que el
documento no dice.

Peor aún: si borras una celda después de ejecutarla, sus variables siguen en el núcleo. Tu *notebook*
funciona en tu equipo, pero falla en el de otra persona, que no tiene esa variable.

La solución es una costumbre: antes de dar por bueno un *notebook*, **reinicia el núcleo y ejecuta todas
las celdas en orden** ("Restart Kernel and Run All Cells" en JupyterLab, o "Restart" y "Run All" en VS
Code). Si funciona así, el resultado es reproducible.

### Cuándo cada uno

| | *Notebook* | Script |
| --- | --- | --- |
| Para qué | Explorar datos, probar ideas, enseñar paso a paso | Programas que se usan y se repiten |
| Ejecución | Celda a celda, en cualquier orden | Entero, de principio a fin |
| Resultados | Guardados en el documento, con gráficos | Se calculan en cada ejecución |
| Pruebas | Difíciles | pytest, como en la lección [Comprobar tu código con pruebas](../01-python-para-ia/18-comprobar-tu-codigo-con-pruebas.md) |
| Git | Diffs difíciles de leer: el fichero es JSON, con resultados dentro | Diffs claros, línea a línea |
| Reutilizar | Copiar y pegar celdas | Importar funciones |

El flujo habitual combina los dos: **exploras en un *notebook*** hasta saber qué quieres hacer y,
cuando el código funciona, **lo pasas a un script**, con funciones y pruebas. El *notebook* puede seguir
existiendo para explorar, pero importando las funciones del script en lugar de copiarlas.

## Ejemplos

### En el proyecto conductor

Para la práctica del Módulo 2,
[Qué criaturas se parecen](../02-matematicas-para-ia/13-que-criaturas-se-parecen.md), un *notebook*
habría sido perfecto para la fase de exploración: probar la similitud sin escalar, ver que todos los
cosenos salían altos, probar mín-máx y luego la estandarización, mirando la tabla en cada paso. Una vez
decidido el método, el resultado se escribió como script, con sus funciones y sus pruebas, para que
cualquiera lo ejecute igual con una orden.

### En el mundo real

Un equipo de análisis entrega un informe sobre las ventas del trimestre como *notebook*. La dirección lo
abre tres meses después para actualizarlo con datos nuevos, y no funciona: una celda usa una variable
que se creó en otra que alguien borró, y el orden de ejecución original no está escrito en ningún sitio.
Desde entonces, el equipo exige que cada *notebook* entregado se haya ejecutado entero tras reiniciar el
núcleo, y pasa a scripts lo que se repite cada trimestre.

### Contraejemplo o caso límite

Un *notebook* guarda los resultados de cada celda dentro del fichero, también los que contienen datos.
Si una celda imprime una clave de API o los datos personales de un cliente, ese texto queda guardado en
el `.ipynb` y viaja con él a Git. Antes de hacer commit de un *notebook*, borra los resultados
("Clear All Outputs") o revisa qué contienen.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa un *notebook* para explorar datos, probar ideas rápidas con gráficos y tablas, o explicar un
  análisis paso a paso a otra persona.
- Reinicia el núcleo y ejecútalo entero antes de compartirlo.

**Cuándo no:**

- No pongas en producción código que vive en un *notebook*: pásalo a un script con pruebas.
- No guardes en Git *notebooks* con resultados que contienen datos sensibles o claves.

## Resumen

- Un *notebook* mezcla celdas de código y de texto, y guarda los resultados en el documento.
- Las celdas se ejecutan en un núcleo que conserva las variables entre una y otra.
- El estado oculto hace que el resultado dependa del orden de ejecución; reinicia y ejecuta todo para
  comprobarlo.
- Explora en un *notebook* y pasa a un script con pruebas lo que se va a repetir.
- `uv run jupyter lab` abre JupyterLab con el Python del curso; VS Code abre los `.ipynb` directamente.

## Siguiente lección

[HTTP, REST y JSON](10-http-rest-y-json.md)
