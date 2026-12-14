---
id: 03-01-08
titulo: "Calidad del dato"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [03-01-01]
volatilidad: estable
revisado: 2026-12
---

# Calidad del dato

## Qué vas a aprender

- Qué significa que unos datos tengan calidad, en cinco dimensiones que se pueden comprobar.
- Cómo se escriben las comprobaciones en un *pipeline* y qué hacer con lo que encuentran: detenerse o
  avisar.
- Por qué una comprobación que nunca falla puede ser el peor error.

## La idea clave

Los datos con errores no avisan: un modelo entrenado con ellos aprende los errores y un informe los
suma. La **calidad del dato** se comprueba con reglas escritas en el *pipeline*, que miran si los datos
están completos, son válidos, no se repiten, son coherentes y están al día. Lo grave detiene el
*pipeline* antes de cargar; lo dudoso se anota en un informe y sigue adelante.

## Explicación

### Por qué comprobar

Un error en los datos es más difícil de ver que uno en el código. Un programa con un fallo se detiene
con una excepción; unos datos con un fallo siguen su camino y aparecen meses después, como un informe
que no cuadra o un modelo que predice mal para un grupo de clientes. Por eso los *pipelines* comprueban
la **[calidad del dato](../../glosario.md#c)** en cada ejecución, igual que el código tiene pruebas.

### Cinco dimensiones

Las comprobaciones se agrupan en cinco preguntas. Los ejemplos son del *pipeline* del catálogo de la
práctica:

| Dimensión | Pregunta | Comprobación del catálogo |
| --- | --- | --- |
| Completitud | ¿Está todo lo que debería? | Que cada criatura tenga `id`, nombre, región, origen, tipo, tamaño y comportamiento |
| Validez | ¿Cada valor está dentro de lo permitido? | Que los atributos estén entre 1 y 10, el nivel de desafío entre 1 y 20, la región sea una de las siete del canon y el identificador de Wikidata tenga la forma `Q123` |
| Unicidad | ¿Hay registros repetidos? | Que ningún `id` aparezca dos veces |
| Coherencia | ¿Los datos encajan entre sí? | Que el nivel de desafío no se aleje más de 2 puntos del que da la fórmula de la plantilla con los atributos, el tamaño y los rasgos |
| Actualidad | ¿Son lo bastante recientes? | La copia de Wikidata guarda la fecha en que se descargó, para saber si conviene actualizarla |

No todas las dimensiones importan igual en todos los datos. En las ventas de un día, la actualidad es
crítica; en un catálogo de criaturas mitológicas, casi no importa.

### Errores y avisos

La decisión más importante no es qué comprobar, sino qué hacer cuando algo falla:

- **Error:** el dato está mal y cargarlo haría daño. El *pipeline* se detiene **antes de cargar**, de
  modo que el destino sigue con los datos buenos de la última ejecución. Alguien tiene que arreglar la
  fuente.
- **Aviso:** el dato es dudoso o falta algo que no es imprescindible. El *pipeline* sigue, y el aviso
  queda en un informe que alguien revisa.

La frontera depende del uso. Que falte la descripción en castellano de Wikidata no impide usar el
catálogo, porque la ficha tiene su propia descripción: es un aviso. Que una criatura tenga la fuerza a
12 rompe las reglas del juego: es un error.

En el *pipeline* de la práctica, la validación devuelve un informe con las dos listas, y el paso de
carga solo se ejecuta si la de errores está vacía:

```python
@dataclass
class QualityReport:
    """Lo que encuentra la validación: los errores detienen el pipeline; los avisos, no."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
```

Cada regla es un `if` que añade un mensaje a una de las listas. Por ejemplo, la de validez de los
atributos:

```python
for attribute in ATTRIBUTES:
    value = row[attribute]
    if pd.isna(value) or not 1 <= value <= 10:
        report.errors.append(f"{name}: {attribute} debe ser un entero de 1 a 10, y es {value}")
```

### Lo que encontró el catálogo

Con el canon y la copia de Wikidata de diciembre de 2026, la validación no encuentra ningún error y da
9 avisos:

```text
Informe de calidad: 0 errores, 9 avisos
  aviso: anzu: Wikidata no tiene su descripción en castellano
  aviso: draugr: Wikidata no tiene su descripción en castellano
  aviso: leshy: Wikidata no tiene su descripción en castellano
  aviso: lindworm: Wikidata no tiene su descripción en castellano
  aviso: musussu: Wikidata no tiene su descripción en castellano
  aviso: rusalkas: Wikidata no tiene su descripción en castellano
  aviso: tsuchigumo: Wikidata no tiene su nombre en castellano
  aviso: tsuchigumo: Wikidata no tiene su descripción en castellano
  aviso: zmey: Wikidata no tiene su descripción en castellano
```

Son avisos de completitud de la fuente externa: Wikidata tiene esas criaturas, pero nadie ha escrito
aún su descripción en castellano. No se pueden arreglar en el *pipeline*, porque la fuente no es
nuestra; se documentan en el `README.md` del catálogo, para que quien lo use lo sepa. Y si alguien
añade esas descripciones en Wikidata, la próxima vez que se actualice la copia los avisos
desaparecerán solos.

Para ver un error, basta con estropear los datos en memoria: si una criatura aparece dos veces y otra
tiene la fuerza a 12, la validación devuelve esto, y el *pipeline* se detiene sin escribir nada:

```text
each-uisge: el id está repetido
anzu: fuerza debe ser un entero de 1 a 10, y es 12
```

### Dónde comprobar

Las comprobaciones se ponen donde un error es más barato de parar:

1. **Al entrar**, sobre lo extraído: ¿llegó el fichero?, ¿tiene las columnas esperadas?
2. **Después de transformar**, sobre la tabla final: las cinco dimensiones.
3. **Antes de cargar**, como barrera: si hay errores, no se carga.

Las comprobaciones de esta lección están escritas en Python, a mano, para que veas la idea. En la
lección anterior viste las pruebas de datos de dbt, que hacen lo mismo dentro del almacén. Y cuando
quien produce los datos y quien los usa son equipos distintos, acuerdan por escrito qué forma y qué
calidad deben tener: es un contrato de datos, que verás con el gobierno del dato en el
[Módulo 5](../05-gobierno-del-dato/README.md).

## Ejemplos

### En el proyecto conductor

La coherencia del nivel de desafío es una regla propia de *El Bestiario*: la plantilla de ficha da una
fórmula a partir de los atributos, el tamaño y los rasgos, y permite ajustar el resultado a mano en
2 puntos como mucho. La validación recalcula la fórmula y avisa si una ficha se pasa del ajuste. Hoy
ninguna lo hace; si alguien amplía el canon y se equivoca al calcular, el aviso lo dirá.

### En el mundo real

Una tienda en línea carga cada noche sus pedidos en el almacén. Su *pipeline* se detiene si hay pedidos
sin cliente o con importe negativo (validez), si un pedido aparece dos veces (unicidad) o si el fichero
del día tiene menos de la mitad de pedidos que la media (completitud: probablemente la extracción
falló). Avisa, sin detenerse, si un producto no tiene categoría, y envía el informe al equipo de datos
cada mañana.

### Contraejemplo o caso límite

Al escribir el *pipeline* de la práctica, la primera versión de la validación daba 0 avisos. Parecía
una buena noticia y era un fallo: comprobaba si faltaba la descripción con `valor is None`, pero pandas
guarda los huecos de las columnas de texto como `NaN`, que no es `None`. La regla nunca se cumplía. Se
corrigió con `pd.isna(valor)`, que reconoce cualquier hueco. La lección: **prueba también que tus
comprobaciones fallan** cuando deben. Las pruebas del *pipeline* lo hacen, con datos estropeados a
propósito.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Comprueba la calidad en cada ejecución del *pipeline*, no una vez a mano.
- Detén el *pipeline* antes de cargar cuando un error haría daño a quien usa los datos.
- Avisa sin detener cuando el problema es menor o está en una fuente que no controlas, y documéntalo.

**Cuándo no:**

- No conviertas todo en error: un *pipeline* que se detiene por cualquier cosa acaba con las
  comprobaciones desactivadas.
- No confíes en una comprobación que nunca ha fallado: pruébala con datos malos.

## Resumen

- La calidad del dato se mide en completitud, validez, unicidad, coherencia y actualidad.
- Las comprobaciones son reglas escritas en el *pipeline* que se ejecutan siempre.
- Los errores detienen el *pipeline* antes de cargar; los avisos van a un informe.
- El catálogo de *El Bestiario* tiene 0 errores y 9 avisos, todos de la fuente externa.
- Una comprobación que nunca falla puede estar rota: pruébala con datos malos.

## Siguiente lección

[Data lake, data warehouse y lakehouse](09-data-lake-data-warehouse-y-lakehouse.md)
