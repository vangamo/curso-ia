---
id: 03-01-05
titulo: "Extraer datos de fuentes abiertas"
parte: 03
modulo: 01
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-10, 03-01-02]
volatilidad: estable
revisado: 2026-12
---

# Extraer datos de fuentes abiertas

## Qué vas a aprender

- De qué formas se extraen datos de una fuente externa: ficheros descargables, API y páginas web.
- Qué comprobar antes de usar datos ajenos: la licencia, los límites de uso y cómo identificar cada
  registro sin ambigüedad.
- Por qué un *pipeline* guarda una copia de lo que descarga y cómo se actualiza esa copia.

## La idea clave

Extraer datos de fuera es fácil; extraerlos bien no tanto. Antes de descargar, mira la **licencia**:
decide si puedes usarlos. Al descargar, respeta los **límites** de la fuente e identifícate. Para
enlazar sus datos con los tuyos, usa **identificadores fijos**, nunca nombres. Y guarda una **copia** de
lo descargado, para que tu resultado no cambie cada vez que cambia la fuente o se cae la red.

## Explicación

### Tres formas de extraer

Cuando los datos están fuera de tu sistema, hay tres formas habituales de traerlos:

| Forma | Cómo es | Ventajas | Problemas |
| --- | --- | --- | --- |
| Ficheros descargables | La fuente publica un CSV, un JSON o un Parquet, a veces cada día | Sencillo y completo | Tamaño: a veces son gigabytes para usar unas filas |
| API | Pides lo que necesitas y la fuente responde, casi siempre en JSON, como en [HTTP, REST y JSON](../../02-bases-tecnicas/03-entorno-de-desarrollo/10-http-rest-y-json.md) | Pides justo lo que quieres, y la fuente dice cómo usarla | Límites de peticiones y cambios de versión |
| Páginas web | Lees el HTML y sacas los datos de él, lo que se llama raspar (*scraping*) | Sirve cuando no hay otra forma | Frágil, lento y con licencias y condiciones de uso poco claras |

Prefiere este orden: fichero, API y, solo si no hay otra opción y las condiciones lo permiten, la web.
Raspar una página se rompe en cuanto cambia su diseño, y muchas webs lo prohíben en sus condiciones.

### Antes de descargar: la licencia

Que unos datos estén en internet no significa que puedas usarlos. La licencia dice qué puedes hacer
con ellos, y conviene leerla antes de escribir una línea de código:

- **Dominio público o CC0:** puedes usarlos para lo que quieras, sin citar la fuente, aunque citarla es
  buena práctica. Es el caso de Wikidata.
- **Licencias que piden atribución, como CC BY:** puedes usarlos si dices de dónde vienen.
- **Licencias que piden compartir igual, como CC BY-SA:** lo que hagas con ellos tiene que publicarse
  con la misma licencia. Es el caso de los textos de Wikipedia, y por eso el curso no los usa.
- **Sin licencia clara:** no los uses. Ante la duda, no se incorporan.

Las licencias, la propiedad intelectual y los datos personales se ven a fondo en el
[Módulo 6](../06-privacidad-legislacion-y-propiedad-intelectual/README.md). Aquí basta con la regla:
anota la fuente y la licencia de cada dato que extraes.

### Al descargar: límites e identificación

Una API pública la paga alguien, y protege su servicio con **límites de uso**: cuántas peticiones
aceptan por segundo o por día. Si te pasas, responden con el [código de estado](../../glosario.md#c) 429, "demasiadas
peticiones", y a veces con una cabecera `Retry-After` que dice cuántos segundos esperar. Un buen
extractor:

- **Pide muchos registros por petición** cuando la API lo permite, en lugar de uno por uno.
- **Espera y reintenta** si recibe un 429, sin insistir de inmediato.
- **Se identifica** con la cabecera `User-Agent`, que dice qué programa hace las peticiones. Muchas API,
  como la de Wikidata, lo piden, y bloquean a quien no lo envía. En un proyecto tuyo, pon el nombre del
  programa y una forma de contactar contigo. No envíes nunca [datos personales](../../glosario.md#d) que no sean necesarios.

Este es el fragmento del *pipeline* de la práctica que pide elementos a Wikidata:

```python
def _get_entities(client: httpx.Client, ids: list[str], props: str) -> dict[str, Any]:
    """Pide a Wikidata varios elementos en una sola petición, y espera si nos pide calma."""
    params = {"action": "wbgetentities", "ids": "|".join(ids), "props": props,
              "languages": "es|en", "sitefilter": "eswiki", "format": "json"}
    for attempt in range(3):
        response = client.get(WIKIDATA_API, params=params)
        if response.status_code != 429:  # 429: "demasiadas peticiones"
            response.raise_for_status()
            return response.json()["entities"]
        time.sleep(int(response.headers.get("retry-after", "10")))
    response.raise_for_status()
    return {}
```

El cliente se crea con `httpx.Client(headers={"User-Agent": USER_AGENT})`, con un `User-Agent` genérico
del curso. Al preparar la práctica, la búsqueda de Wikidata respondió con 429 después de unas diez
peticiones seguidas; en cambio, los 22 elementos del canon se descargan en una sola petición.

### Enlazar: identificadores fijos, no nombres

Para completar tus datos con los de una fuente externa tienes que saber qué registro de la fuente
corresponde a cada uno de los tuyos. La tentación es buscar por nombre, y falla:

- **Nombres repetidos.** Al buscar "cuélebre" en Wikidata, el primer resultado es el elemento genérico
  "dragón". Al buscar "kappa", aparecen la letra griega y una marca de ropa.
- **Nombres en otro idioma.** El anzû se llama "Zu" en inglés e "Imdugud" en castellano.
- **Nombres que cambian.** Si alguien corrige una etiqueta, tu búsqueda deja de encontrarla.

La solución es un **identificador estable**: un código que la fuente asigna a cada registro y no cambia
nunca. En Wikidata, cada elemento tiene uno que empieza por Q: el cuélebre es `Q1146797`. El *pipeline*
de la práctica tiene un fichero de configuración, `fuentes.yaml`, con el identificador de cada
criatura, elegido a mano una vez y comprobado:

```yaml
cuelebre: Q1146797
kappa: Q335140       # el yōkai (no la letra griega ni la marca de ropa)
```

Elegirlos a mano lleva un rato, pero solo se hace una vez y el enlace no se rompe. Si una criatura no
tiene un buen elemento, su valor se deja vacío y el informe de calidad lo avisa.

### Después: guardar una copia

Si tu *pipeline* descarga los datos cada vez que se ejecuta, su resultado depende de la red y del día:
la fuente cambia una descripción y tu catálogo cambia sin que hayas tocado nada. Por eso el *pipeline*
de la práctica guarda una **copia** de lo que descarga, `wikidata.json`, con solo los campos que usa y
la fecha y la licencia:

```json
"Q1146797": {
  "nombre": {"en": "Cuélebre", "es": "Cuélebre"},
  "descripcion": {"en": "creature in Asturian and Cantabrian mythology",
                  "es": "criatura mitológica del noroeste de la península ibérica"},
  "parte_de": ["Q3757257"],
  "articulo_es": "Cuélebre"
}
```

El *pipeline* lee la copia por defecto. Así sus pruebas no usan la red, funciona sin conexión y da
siempre el mismo resultado. Para actualizarla, se ejecuta con una opción:

```bash
uv run python 03-datos/01-ingenieria-de-datos/14-construye-el-pipeline-del-catalogo/pipeline.py --actualizar-wikidata
```

La copia nueva se revisa con `git diff` antes de guardarla en el repositorio: así ves exactamente qué
cambió en la fuente y decides si lo aceptas.

## Ejemplos

### En el proyecto conductor

El *pipeline* del catálogo completa las fichas con Wikidata: el nombre y la descripción en castellano y
en inglés, la mitología a la que pertenece cada criatura (la propiedad P361, "es parte de") y el título
de su artículo en la Wikipedia en castellano, solo como referencia. Del cuélebre, Wikidata dice que es
parte de la "mitología asturiana", lo que confirma la tradición de su ficha.

### En el mundo real

Un comparador de energía publica cada día los precios de la electricidad. El operador del sistema
eléctrico ofrece esos datos en una API, con sus condiciones de uso. El *pipeline* del comparador pide
cada mañana los precios del día por su identificador de indicador, no por su nombre, espera si la API
le pide calma, y guarda la respuesta del día en un fichero JSON. Si un día hay que recalcular algo, usa
el fichero guardado, no vuelve a pedirlo.

### Contraejemplo o caso límite

Un equipo raspa las fichas de productos de la web de un competidor para comparar precios. A los tres
meses, el competidor cambia el diseño de su web y el extractor deja de funcionar; además, sus
condiciones de uso prohibían copiar el contenido. Raspar datos ajenos sin permiso es frágil y puede ser
ilegal: busca antes una fuente con API y licencia.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa fuentes con licencia clara y compatible con tu uso, y anota fuente y licencia.
- Usa identificadores estables para enlazar los datos externos con los tuyos.
- Guarda una copia de lo descargado y actualízala a propósito, revisando los cambios.

**Cuándo no:**

- No uses datos sin licencia clara, aunque estén en internet.
- No raspes una web si hay un fichero o una API, ni si sus condiciones lo prohíben.
- No enlaces registros por su nombre.

## Resumen

- Los datos externos se extraen de ficheros, de API o, como último recurso, de páginas web.
- Antes de descargar, la licencia: CC0 permite todo, CC BY pide citar y CC BY-SA obliga a compartir
  igual.
- Al descargar, pide en bloque, espera y reintenta si la API responde 429, y identifícate con el
  `User-Agent`.
- Enlaza tus datos con los de la fuente por identificadores estables, nunca por nombres.
- Guarda una copia de lo descargado: tu resultado no dependerá de la red ni de cambios de la fuente.

## Siguiente lección

[ETL y ELT](06-etl-y-elt.md)
