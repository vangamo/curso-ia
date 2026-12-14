---
id: 03-01-01
titulo: "Los datos de un sistema de IA"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: []
volatilidad: estable
revisado: 2026-12
---

# Los datos de un sistema de IA

## Qué vas a aprender

- De dónde salen los datos que usa un sistema de IA y por qué casi nunca llegan listos para usar.
- Qué hace la ingeniería de datos y en qué se diferencia de la ciencia de datos y del Machine Learning.
- Qué es un *pipeline* de datos y qué pasos tiene.

## La idea clave

Un [modelo](../../glosario.md#m) solo aprende o responde con lo que le das, y los datos casi nunca están donde ni como los
necesitas: repartidos en varios sitios, en formatos distintos, con huecos y errores. La **ingeniería de
datos** construye el camino que los lleva desde sus fuentes hasta donde se usan, limpios y comprobados.
Ese camino, escrito como un programa que se puede repetir, es un ***pipeline* de datos**.

## Explicación

### El problema: los datos no vienen listos

En la Parte II hiciste una tabla con las fichas de *El Bestiario* en pandas. Funcionó porque las fichas
estaban en una carpeta, con el mismo formato y sin errores. Un sistema de IA de verdad no lo tiene tan
fácil:

- **Los datos están repartidos.** Una tienda tiene las ventas en su [base de datos](../../glosario.md#b), el catálogo en un
  programa de gestión, las visitas de la web en ficheros de registro y las opiniones en un servicio
  externo.
- **Cada fuente tiene su formato.** Una exporta [CSV](../../glosario.md#c), otra responde con
  [JSON](../../glosario.md#j) desde una [API](../../glosario.md#a), otra guarda
  ficheros con millones de filas.
- **Tienen errores.** Precios negativos, fechas imposibles, clientes duplicados, campos vacíos.
- **Cambian.** Cada día hay ventas nuevas, y un proveedor cambia el nombre de una columna sin avisar.

Si alimentas un modelo con esos datos tal cual, aprende de los errores. Si cada persona del equipo los
prepara a mano en su equipo, nadie obtiene el mismo resultado dos veces.

### Qué hace la ingeniería de datos

La ingeniería de datos se ocupa de que los datos lleguen a quien los necesita: completos, correctos, en
un formato útil y a tiempo. No decide qué modelo entrenar ni qué pregunta responder; construye y
mantiene el camino.

Es fácil confundirla con dos disciplinas vecinas:

| Disciplina | Pregunta que responde | Qué produce |
| --- | --- | --- |
| Ingeniería de datos | ¿Cómo llegan los datos, limpios y a tiempo? | *Pipelines*, tablas, almacenes de datos |
| Análisis y ciencia de datos | ¿Qué dicen los datos? | Informes, gráficos, conclusiones |
| [Machine Learning](../../glosario.md#a) | ¿Qué patrón se puede aprender de los datos? | Modelos que predicen o generan |

En un equipo pequeño, la misma persona hace las tres cosas. En uno grande, son puestos distintos. En
los dos casos, el modelo es tan bueno como los datos que recibe.

### El *pipeline* de datos

Un **[*pipeline* de datos](../../glosario.md#p)** es una secuencia de pasos que toma datos de una o
varias fuentes, los transforma y los deja en un destino. Lo importante es que está escrito como un
programa: se puede ejecutar otra vez, mañana o con datos nuevos, y da el mismo resultado con los mismos
datos.

```mermaid
flowchart LR
    subgraph fuentes ["Fuentes"]
        f1["Ficheros"]
        f2["API"]
        f3["Bases de datos"]
    end
    fuentes --> ext["Extraer"]
    ext --> tra["Transformar<br/>y limpiar"]
    tra --> val["Comprobar<br/>la calidad"]
    val --> alm[("Almacén<br/>de datos")]
    alm --> u1["Análisis<br/>e informes"]
    alm --> u2["Entrenar<br/>modelos"]
    alm --> u3["Aplicaciones<br/>con IA"]
```

Casi todos los *pipelines* tienen estos pasos, con un nombre u otro:

1. **Extraer:** leer los datos de cada fuente, sin cambiarlos.
2. **Transformar:** unir las fuentes, poner los mismos nombres y tipos, quitar duplicados y calcular
   lo que haga falta.
3. **Comprobar la calidad:** detener el proceso si algo está mal, o avisar si es dudoso.
4. **Cargar:** guardar el resultado donde lo vayan a leer.

Este módulo recorre cada paso: los formatos en que llegan y se guardan los datos (lecciones 02 y 03),
cómo consultarlos con [SQL](../../glosario.md#s) (04), cómo extraerlos (05), cómo transformarlos (06 y 07) y comprobarlos
(08), dónde guardarlos (09 a 11) y cómo ejecutar el *pipeline* de forma fiable (12 y 13). Al final,
construyes uno de verdad.

### Por qué importa en IA

Los datos deciden más que el modelo. Dos ejemplos de lo que verás en el curso:

- **Para entrenar un modelo** (Parte IV), necesitas una tabla con una fila por ejemplo y una columna
  por dato, sin huecos ni errores, y la misma tabla cada vez que repites el experimento.
- **Para responder con documentos** (Parte VI), el asistente busca en tus textos. Si están duplicados,
  desactualizados o mal troceados, responde mal aunque el modelo sea excelente.

## Ejemplos

### En el proyecto conductor

*El Bestiario* tiene sus datos en 22 fichas de Markdown, cada una con su *frontmatter*. Para las
prácticas de Machine Learning de la Parte IV hace falta otra cosa: una tabla con una fila por criatura,
los tipos correctos y datos de una fuente externa abierta, Wikidata, que confirman a qué tradición
pertenece cada una. En este módulo construyes el *pipeline* que la genera: lee las fichas y Wikidata,
une las dos fuentes, comprueba la calidad y escribe el catálogo en
[`proyectos/el-bestiario/datos/`](../../../proyectos/el-bestiario/datos/README.md). Cualquiera puede
volver a ejecutarlo y obtener el mismo catálogo.

### En el mundo real

Una cadena de librerías quiere recomendar libros en su web. Cada noche, un *pipeline* lee las ventas
del día de la base de datos de las tiendas, el catálogo del programa de gestión y las visitas de la web.
Quita los pedidos de prueba y los duplicados, une las tres fuentes y deja una tabla con lo que compró y
miró cada cliente. El modelo de recomendaciones se entrena con esa tabla. Si el *pipeline* falla una
noche, el modelo sigue recomendando con los datos del día anterior, y alguien recibe un aviso.

### Contraejemplo o caso límite

No todo necesita un *pipeline*. Si te pasan un CSV para un análisis que harás una sola vez, ábrelo con
pandas y ya está: escribir un *pipeline* con pruebas sería más trabajo que el análisis. Merece la pena
cuando los datos se actualizan, cuando el proceso se repite o cuando otras personas dependen del
resultado.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Escribe un *pipeline* cuando los datos vienen de varias fuentes o se actualizan con el tiempo.
- Escríbelo cuando otras personas, un informe o un modelo dependen del resultado y necesitan que sea el
  mismo cada vez.

**Cuándo no:**

- Para un análisis de una sola vez con un fichero que ya tienes, un [*notebook*](../../glosario.md#n) o un programa corto
  bastan.
- No empieces por las herramientas: primero entiende qué fuentes tienes y qué necesita quien usa los
  datos.

## Resumen

- Los datos de un sistema de IA vienen de varias fuentes, en formatos distintos, con errores y cambios.
- La ingeniería de datos construye y mantiene el camino de las fuentes a quien los usa.
- Un *pipeline* de datos es ese camino escrito como programa: extraer, transformar, comprobar y cargar.
- Un modelo aprende de los datos que recibe, errores incluidos: la calidad de los datos limita la del
  sistema.

## Siguiente lección

[Formatos de texto: CSV, JSON, YAML y TOML](02-formatos-de-texto-csv-json-yaml-y-toml.md)
