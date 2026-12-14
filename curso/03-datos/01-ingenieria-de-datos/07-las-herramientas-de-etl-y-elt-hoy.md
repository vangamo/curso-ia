---
id: 03-01-07
titulo: "Las herramientas de ETL y ELT hoy"
parte: 03
modulo: 01
nivel: intermedio
tipo: herramienta
esencial: pendiente
prerrequisitos: [03-01-04, 03-01-06]
volatilidad: volatil
revisado: 2026-12
---

# Las herramientas de ETL y ELT hoy

## Qué vas a aprender

- Qué tipos de herramientas de ETL y ELT hay y cómo se construye un proceso con cada uno.
- Qué significa de verdad que una herramienta sea de código abierto, y en qué se diferencia de las
  licencias que solo dejan ver el código, del modelo *open core* y de los servicios gestionados.
- Cuáles son las herramientas más usadas, cómo se instalan o se contratan, y cómo transformar el
  catálogo de *El Bestiario* con dbt y DuckDB en tu equipo.

## La idea clave

Las herramientas de ETL y ELT hacen tres trabajos: **mover** datos de las fuentes al destino,
**transformarlos** y, a veces, **dibujar** el proceso para no programarlo. Unas son de código abierto y
las instalas tú; otras son empresariales y se pagan por uso o por licencia. La más pedida en las ofertas
de empleo para transformar es **dbt**, que organiza las transformaciones como ficheros SQL con pruebas,
y funciona gratis en tu portátil con DuckDB.

## Explicación

Los datos de esta lección se comprobaron en diciembre de 2026 en las páginas oficiales de cada
producto. Las licencias, los planes y los precios cambian a menudo: antes de decidir, revisa la fuente.

### Tres formas de construir un proceso

| Tipo | Cómo se construye el proceso | Ejemplos |
| --- | --- | --- |
| Con código | Escribes Python o SQL en ficheros, que se guardan en Git, con revisiones y pruebas | dbt, dlt, el *pipeline* de la práctica |
| Con un editor visual | Arrastras cajas (leer, filtrar, unir, escribir) y las conectas con flechas en una interfaz web o de escritorio | Apache NiFi, Apache Hop, Informatica, Qlik Talend, Matillion, Azure Data Factory |
| Con conectores ya hechos | Eliges la fuente (una base de datos, un CRM, una hoja de cálculo) y el destino en una lista, das las credenciales y la herramienta copia los datos cada cierto tiempo | Fivetran, Airbyte, Meltano |

Los tres tipos se combinan. Un montaje muy habitual en ELT es un servicio de conectores que copia los
datos en bruto al almacén y dbt que los transforma dentro con SQL.

### Código abierto, código visible y empresarial

"Gratis" y "de código abierto" no son lo mismo, y en este sector la diferencia importa.

- **[Código abierto](../../glosario.md#c)** (*open source*): la licencia te deja usar, estudiar,
  modificar y redistribuir el programa para cualquier fin, también comercial. Las más habituales en
  datos son **Apache 2.0** y **MIT**, muy permisivas. Lo certifica una lista de licencias aprobadas por
  la Open Source Initiative.
- **Código visible** (*source-available*): puedes leer el código, e incluso usarlo gratis, pero la
  licencia restringe algo, casi siempre ofrecerlo como servicio a terceros. Son la **Elastic License
  2.0 (ELv2)** y la **Business Source License (BSL)**. No son de código abierto, aunque el código esté
  en GitHub. Para usarlas dentro de tu empresa suelen bastar; para montar un negocio sobre ellas, no.
- ***Open core***: el núcleo es de código abierto y la empresa vende aparte funciones de pago o la
  versión en la nube. dbt, dlt y Airbyte siguen este modelo.
- **[Servicio gestionado](../../glosario.md#s)**: la empresa o la nube ejecuta la herramienta por ti y
  pagas por uso o por suscripción. No instalas nada, no actualizas nada y no controlas dónde se ejecuta.

Antes de adoptar una herramienta, mira qué licencia tiene la parte que vas a usar, no la del proyecto en
general. Las licencias de software y de datos se ven a fondo en el
[Módulo 6](../06-privacidad-legislacion-y-propiedad-intelectual/README.md).

### Las herramientas

**De código abierto:**

| Herramienta | Tipo | Licencia | Cómo se instala | Cómo se usa |
| --- | --- | --- | --- | --- |
| dbt Core | Transformación con SQL (ELT) | Apache 2.0 | `uv add dbt-duckdb` (o el adaptador de tu almacén) | Ficheros SQL y YAML, y `dbt build` en la terminal |
| dlt | Extracción y carga desde Python | Apache 2.0 (su producto comercial, dltHub, tiene licencia propia) | `uv add "dlt[duckdb]"` | Un programa de Python que define fuentes y llama a `pipeline.run()` |
| Meltano | Conectores (extracción y carga) | MIT | Paquete de Python | Un fichero YAML con los conectores y órdenes en la terminal |
| Apache NiFi | Editor visual, sobre todo para flujos continuos | Apache 2.0 | Programa Java o imagen de Docker | Interfaz web en la que conectas procesadores |
| Apache Hop | Editor visual | Apache 2.0 | Programa Java de escritorio o imagen de Docker | Interfaz de escritorio con canalizaciones y flujos |
| Airbyte | Conectores, con interfaz web | Código visible: la plataforma y buena parte de los conectores, ELv2 | `abctl local install`, que monta un clúster de Kubernetes dentro de Docker | Interfaz web en la que eliges fuente y destino |

dlt y Meltano llevan los conectores a tu código; Airbyte los lleva a una plataforma con interfaz. Su
documentación pide al menos 8 GB de RAM solo para Airbyte, y por eso no lo probamos aquí.

**Empresariales y gestionadas:**

| Herramienta | Tipo | Cómo se paga | Cómo se contrata | Cómo se usa |
| --- | --- | --- | --- | --- |
| Fivetran | Conectores gestionados | Por filas activas al mes (MAR). Plan gratuito de hasta 500.000 | Alta en su web | Interfaz web: eliges conectores y destino |
| dbt platform (antes dbt Cloud) | dbt gestionado, con editor web y programación | Por puesto. Plan Developer gratuito para una persona | Alta en su web | Editor web sobre un repositorio de Git |
| Informatica | Suite de integración, con editor visual | Licencia o suscripción negociada con ventas | Ventas o *marketplace* de la nube | Interfaz web y de escritorio |
| Qlik Talend | Suite de integración, con editor visual | Suscripción negociada con ventas | Ventas | Editor visual |
| Matillion | ELT con editor visual en la nube | Suscripción o pago por uso, según el plan | Web o *marketplace* de la nube | Editor web sobre tu almacén |
| AWS Glue, Azure Data Factory, Google Cloud Dataflow | Servicios de cada nube | Pago por uso de cómputo | Desde la cuenta de la nube | Consola web, editor visual o código (Python, Spark, Apache Beam) |

Dos movimientos recientes del mercado: Fivetran y dbt Labs se fusionaron en junio de 2026, así que los
conectores más usados y la herramienta de transformación más usada son ahora de la misma empresa; y la
versión 2 de dbt Core, en pruebas, se basa en un nuevo motor de dbt Labs, también Apache 2.0.

### Cómo se contratan y cómo se trabaja con las empresariales

Las empresariales se contratan de cuatro formas:

- **Prueba gratuita**, de 14 o 30 días, para evaluar.
- **Pago por uso**, con tarjeta, como Fivetran o los servicios de la nube.
- **Licencia o suscripción anual**, negociada con el equipo de ventas.
- **El *marketplace* de tu nube**, que lo suma a la factura que tu empresa ya paga.

Para trabajar con ellas no se instala nada: entras en una interfaz web, das las credenciales de las
fuentes y del destino, y configuras qué copiar y cada cuánto. Casi todas tienen además una API o un SDK
de Python para automatizarlas.

¿Se puede probar alguna gratis y sin tarjeta? Fivetran y la dbt platform tienen planes gratuitos, pero
necesitan un almacén de datos en la nube al que conectarse, así que el curso no las guía. Lo que hacen
lo practicas con dbt Core, que es la misma forma de trabajar.

### Prueba en local: dbt con DuckDB

dbt es la herramienta más pedida en las ofertas de datos para transformar, y funciona con DuckDB sin
servidor, así que es la que pruebas. dbt no mueve datos: toma tablas ya cargadas y crea tablas nuevas
con consultas `SELECT` que escribes en ficheros. Cada fichero es un **modelo**. dbt averigua el orden en
que ejecutarlos, los crea en el almacén y comprueba los datos con pruebas que declaras en YAML.

El proyecto está en
[`codigo/03-datos/01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy/bestiario/`](../../../codigo/03-datos/01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy/bestiario/)
y hace un ELT sobre el catálogo de la práctica:

```text
bestiario/
├── dbt_project.yml              # el proyecto: nombre, perfil y opciones
├── profiles.yml                 # dónde están los datos: una base de DuckDB en esta carpeta
└── models/
    ├── sources.yml              # el origen: catalogo.parquet, con dos pruebas
    ├── schema.yml               # las pruebas de los modelos
    ├── staging/stg_criaturas.sql
    └── marts/resumen_por_region.sql
```

dbt es una dependencia pesada, de unos 350 MB, y solo la usa esta lección, así que está en un grupo
opcional del proyecto del curso, `dbt`. Lo instalas y lo ejecutas a la vez, desde la carpeta
`bestiario`:

```bash
cd 03-datos/01-ingenieria-de-datos/07-las-herramientas-de-etl-y-elt-hoy/bestiario
uv run --group dbt dbt build
```

El primer modelo, `stg_criaturas.sql`, elige y calcula columnas. `{{ source(...) }}` es la forma de dbt
de nombrar una tabla de origen:

```sql
select
    id, nombre, region, tipo, tamano, comportamiento,
    fuerza + agilidad + astucia + resistencia + magia as suma_atributos,
    len(rasgos) as numero_de_rasgos,
    nivel_desafio
from {{ source('bestiario', 'catalogo') }}
```

El segundo, `resumen_por_region.sql`, lee del primero con `{{ ref('stg_criaturas') }}`. Con esa
referencia, dbt sabe que tiene que crear `stg_criaturas` antes. Así se escriben las capas de la lección
anterior. Las pruebas, en `schema.yml`, comprueban que el `id` no se repite ni falta y que la región es
una de las siete del canon. `dbt build` crea cada modelo y pasa sus pruebas en orden. La salida, resumida:

```text
1 of 9 PASS source_not_null_bestiario_catalogo_id .............................. [PASS in 0.10s]
2 of 9 PASS source_unique_bestiario_catalogo_id ................................ [PASS in 0.03s]
3 of 9 OK created sql table model main.stg_criaturas ........................... [OK in 0.16s]
...
7 of 9 OK created sql table model main.resumen_por_region ...................... [OK in 0.04s]
...
Done. PASS=9 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=9
```

La tabla `resumen_por_region` queda en `bestiario.duckdb`, dentro de esa carpeta:

```text
           region  criaturas  nivel_medio  nivel_maximo  hostiles
     islas-aureas          4         12.3            16         4
bosques-de-abedul          3         12.0            15         1
tierra-entre-rios          3         12.0            14         1
   fiordos-grises          3         10.3            12         1
           branas          3         10.3            13         1
   islas-del-alba          3          9.7            13         2
    brumas-verdes          3          9.3            12         0
```

Tres detalles que conviene saber:

- **dbt envía estadísticas de uso anónimas** a dbt Labs por defecto. El proyecto las desactiva en
  `dbt_project.yml`, con `send_anonymous_usage_stats: false`.
- **dbt crea ficheros que no se suben a Git**: la carpeta `target/`, con el SQL que ejecutó; `logs/`, y
  `.user.yml`, con un identificador anónimo. El `.gitignore` del curso los excluye.
- **La [prueba automática](../../glosario.md#p)** `test_dbt_project.py`, en la carpeta de la lección, ejecuta `dbt build` y
  comprueba el resumen. Se salta si no tienes el grupo `dbt`; para pasarla, usa
  `uv run --group dbt pytest`.

### Cómo elegir

- **Equipo que sabe SQL, con un almacén de datos:** dbt para transformar, con un servicio de conectores
  o dlt para cargar. Es el montaje más habitual hoy.
- **Equipo de Python, pocas fuentes:** dlt o un *pipeline* propio, como el de la práctica.
- **Equipo sin programadores, muchas fuentes de aplicaciones comerciales:** conectores gestionados
  como Fivetran, si el presupuesto lo permite, o Airbyte instalado por la propia empresa.
- **Empresa con una nube ya contratada y poco volumen:** el servicio de esa nube, que suma a la factura
  existente y no hay que instalar.
- **Siempre:** mira la licencia de lo que vas a usar, cuánto costará cuando crezca el volumen y si
  podrás llevarte tus procesos a otra herramienta.

## Ejemplos

### En el proyecto conductor

El *pipeline* de la práctica lee YAML y JSON y escribe ficheros, así que está escrito en Python, como
un ETL. Si *El Bestiario* creciera hasta tener un almacén de datos con los registros de partidas del
Módulo 2, lo natural sería cargar con dlt o con conectores y transformar con modelos de dbt como los de
esta lección.

### En el mundo real

Una empresa de suscripciones tiene sus datos en el CRM, en la plataforma de pagos y en su base de datos.
Contrata un servicio de conectores que los copia cada hora a su almacén, y su equipo de dos analistas
mantiene unos cuarenta modelos de dbt, en un repositorio de Git, que producen las tablas de ingresos y
bajas de clientes. Cada cambio en un modelo pasa por una revisión y por las pruebas antes de llegar a
producción.

### Contraejemplo o caso límite

Una pequeña empresa contrata una suite empresarial de integración para mover datos entre dos sistemas,
porque "es lo que usan las grandes". Paga una licencia anual alta, nadie del equipo sabe usar el editor
visual y los procesos quedan atados al producto. Un programa de cien líneas, o dlt, habría bastado.
Elige la herramienta por el problema, no por el nombre.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa dbt cuando las transformaciones son SQL sobre un almacén de datos y quieres versionarlas y
  probarlas.
- Usa conectores ya hechos, abiertos o gestionados, cuando tienes muchas fuentes estándar, como
  aplicaciones comerciales.
- Usa un editor visual cuando el equipo no programa y los procesos son sencillos.

**Cuándo no:**

- No uses dbt para extraer datos ni para lógica que no sea SQL: no lo hace.
- No adoptes una herramienta de código visible si tu negocio consiste en ofrecerla a terceros.
- No contrates una suite empresarial para un problema que resuelve un programa corto.

## Resumen

- Las herramientas de ETL y ELT se construyen con código, con un editor visual o con conectores ya
  hechos, y se combinan.
- Código abierto (Apache 2.0, MIT) no es lo mismo que código visible (ELv2, BSL) ni que *open core*;
  los servicios gestionados se pagan por uso.
- dbt organiza las transformaciones SQL como modelos con dependencias y pruebas; con DuckDB funciona en
  tu equipo sin servidor.
- Fivetran y la dbt platform tienen planes gratuitos, pero necesitan un almacén en la nube.
- Elige por el equipo, las fuentes, el volumen y el presupuesto, y revisa siempre la licencia.

## Siguiente lección

[Calidad del dato](08-calidad-del-dato.md)
