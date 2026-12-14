# El Bestiario

*El Bestiario* es el proyecto conductor de las Partes I a IV. Es el compendio de criaturas de
**Confluencia**, un mundo de fantasía construido a partir de varias mitologías y tradiciones
folclóricas de dominio público.

Esta carpeta contiene el **canon mínimo** del mundo, es decir, lo que el curso da por fijado. Todas
las prácticas funcionan con este canon. Las lecciones enlazan este fichero en lugar de copiar su
contenido, así que, si el canon cambia, solo cambia aquí.

- [Premisa corta](#premisa-corta): el texto que pegarás en un chatbot cuando una práctica te lo pida.
- [Descripción ampliada](#descripción-ampliada): las regiones, sus criaturas y las fuentes de cada una.
- [Amplía el canon o crea tu propio mundo](#amplía-el-canon-o-crea-tu-propio-mundo): cómo hacerlo con
  ayuda de la IA.

## Premisa corta

Copia el texto completo del bloque y pégalo tal cual cuando una práctica te pida "la premisa de
*El Bestiario*".

```text
Confluencia es un mundo de fantasía formado por siete regiones. Cada región nació de una tradición
mitológica o folclórica distinta, y sus criaturas conservan los rasgos que les dan las fuentes
antiguas de esa tradición:

- Las Islas Áureas (tradición grecorromana): la hidra, las harpías, la quimera y el basilisco.
- Los Fiordos Grises (tradición nórdica): los draugr, los troles y el lindworm.
- Las Brumas Verdes (tradición celta): el each-uisge, la bean sídhe y el púca.
- Las Brañas (folclore del norte de la península ibérica): el cuélebre, el trasgu y el ojáncanu.
- Los Bosques de Abedul (tradición eslava): el leshy, las rusalkas y el zmey.
- Las Islas del Alba (tradición japonesa): el kappa, el nue y el tsuchigumo.
- La Tierra entre Ríos (tradición mesopotámica): el lamassu, el anzû y el mušḫuššu.

El Bestiario es el compendio que describe las criaturas de Confluencia: dónde viven, cómo son y cómo
se comportan.
```

## Descripción ampliada

En Confluencia, cada región mantiene el paisaje y las criaturas de la tradición de la que nació. Por
eso la región es el primer dato de cualquier criatura: dice de qué tradición procede y en qué
fuentes hay que comprobar cómo es.

Las descripciones de este apartado son deliberadamente breves. Cada criatura tiene además su
**ficha** en [`criaturas/`](criaturas/), enlazada desde su nombre en las tablas. La ficha tiene dos
partes:

- **Datos de la tradición** (`tradicion`): el origen, las fuentes, el tipo, el tamaño, el hábitat, el
  comportamiento y los rasgos. Todo sale de las fuentes que cita la ficha.
- **Datos de juego** (`juego`): la fuerza, la agilidad, la astucia, la resistencia, la magia y el
  nivel de desafío. Son decisiones de diseño del curso, no datos de la tradición, y los usarán las
  prácticas de datos y de Machine Learning de las Partes III y IV.

Para crear una ficha nueva, copia la [plantilla de ficha](criaturas/_plantilla.md), que explica cada
campo, sus valores admitidos y cómo se calcula el nivel de desafío. En el
[Módulo 3 de la Parte I](../../curso/01-usar-la-ia/03-prompting-de-usuario/README.md) aprendes a
generar fichas con un *chatbot*, y en la [Parte III](../../curso/03-datos/README.md) se construye a
partir de ellas el catálogo de criaturas, que está en [`datos/`](datos/README.md), junto a los
registros de partidas y sus tablas. Los textos mitológicos de dominio público que procesa el
Módulo 2 de la Parte III están en [`corpus/`](corpus/README.md).

### Las Islas Áureas (tradición grecorromana)

Un archipiélago de costas soleadas, ciénagas y montañas volcánicas.

| Criatura | Cómo es | Fuentes |
| --- | --- | --- |
| [Hidra](criaturas/hidra.md) | Serpiente de muchas cabezas que vive en una ciénaga; por cada cabeza cortada brotan otras | Hesíodo, *Teogonía*; Apolodoro, *Biblioteca* |
| [Harpías](criaturas/harpias.md) | Seres alados, veloces como el viento, que arrebatan la comida y a las personas | Hesíodo, *Teogonía*; Apolonio de Rodas, *Argonáuticas* |
| [Quimera](criaturas/quimera.md) | León por delante, cabra en el centro y serpiente por detrás; echa fuego por la boca | Homero, *Ilíada*, canto VI; Hesíodo, *Teogonía* |
| [Basilisco](criaturas/basilisco.md) | Serpiente pequeña con una mancha blanca en la cabeza, como una corona; mata con la mirada, y su aliento seca las plantas y quiebra las piedras. La comadreja es su enemiga | Plinio el Viejo, *Historia natural*, libro VIII |

### Los Fiordos Grises (tradición nórdica)

Fiordos helados, túmulos funerarios y montañas de piedra desnuda.

| Criatura | Cómo es | Fuentes |
| --- | --- | --- |
| [Draugr](criaturas/draugr.md) | Muertos que no descansan, con una fuerza sobrehumana, que guardan sus túmulos y atormentan a los vivos | Sagas islandesas, como la *Saga de Grettir* |
| [Troles](criaturas/troles.md) | Seres grandes y toscos que viven en las montañas y temen la luz del sol | Folclore escandinavo |
| [Lindworm](criaturas/lindworm.md) | Dragón con forma de serpiente, sin alas o con solo dos patas | Folclore escandinavo y germánico |

### Las Brumas Verdes (tradición celta)

Lagos profundos, colinas cubiertas de niebla y páramos.

| Criatura | Cómo es | Fuentes |
| --- | --- | --- |
| [Each-uisge](criaturas/each-uisge.md) | Caballo de agua de los lagos que arrastra al fondo a quien lo monta | Folclore escocés |
| [Bean sídhe](criaturas/bean-sidhe.md) | Mujer del otro mundo cuyo lamento anuncia una muerte en la familia | Folclore irlandés |
| [Púca](criaturas/puca.md) | Ser que cambia de forma, a menudo un caballo negro, que lleva a sus jinetes en carreras alocadas | Folclore irlandés |

### Las Brañas (folclore del norte de la península ibérica)

Montes húmedos, pastos de montaña, cuevas y fuentes.

| Criatura | Cómo es | Fuentes |
| --- | --- | --- |
| [Cuélebre](criaturas/cuelebre.md) | Gran serpiente alada que guarda tesoros en cuevas y fuentes | Folclore asturiano |
| [Trasgu](criaturas/trasgu.md) | Duende doméstico y travieso que desordena la casa por la noche | Folclore asturiano y cántabro |
| [Ojáncanu](criaturas/ojancanu.md) | Gigante de un solo ojo, cruel, que destroza árboles y rebaños | Folclore cántabro |

### Los Bosques de Abedul (tradición eslava)

Bosques interminables, ríos lentos y lagos.

| Criatura | Cómo es | Fuentes |
| --- | --- | --- |
| [Leshy](criaturas/leshy.md) | Espíritu del bosque que cambia de tamaño y hace que los viajeros se pierdan | Folclore eslavo |
| [Rusalkas](criaturas/rusalkas.md) | Espíritus de los ríos y los lagos que atraen a quien se acerca a la orilla | Folclore eslavo |
| [Zmey](criaturas/zmey.md) | Dragón de varias cabezas | Bylinas rusas; folclore eslavo |

### Las Islas del Alba (tradición japonesa)

Islas montañosas, ríos rápidos y bosques de bambú.

| Criatura | Cómo es | Fuentes |
| --- | --- | --- |
| [Kappa](criaturas/kappa.md) | Criatura de los ríos con un hueco lleno de agua en la cabeza; si el agua se derrama, pierde su fuerza | Folclore japonés |
| [Nue](criaturas/nue.md) | Criatura con cabeza de mono, cuerpo de tanuki, patas de tigre y cola de serpiente | *Cantar de Heike* |
| [Tsuchigumo](criaturas/tsuchigumo.md) | Araña gigante que vive en las montañas | *Tsuchigumo sōshi*, rollo ilustrado del siglo XIV |

### La Tierra entre Ríos (tradición mesopotámica)

Llanuras fértiles entre dos grandes ríos, ciudades amuralladas y desiertos.

| Criatura | Cómo es | Fuentes |
| --- | --- | --- |
| [Lamassu](criaturas/lamassu.md) | Guardián de las puertas con cuerpo de toro o de león, alas de águila y cabeza humana | Relieves asirios |
| [Anzû](criaturas/anzu.md) | Ave gigantesca con cabeza de león | Mito de Anzû |
| [Mušḫuššu](criaturas/musussu.md) | Dragón con cuerpo de serpiente, patas delanteras de león y traseras de águila | Relieves de la Puerta de Ishtar de Babilonia |

### Qué no entra en el canon

- **Figuras sagradas de religiones vivas.** Las criaturas proceden del folclore o de mitologías
  históricas. Ninguna figura que hoy se venera se presenta como criatura o como monstruo.
- **Criaturas de franquicias.** Lo que procede de un juego, una película o una saga moderna, y no de
  la tradición, no forma parte de Confluencia.
- **Versiones modernas protegidas.** Los mitos son de dominio público, pero no necesariamente sus
  traducciones, recopilaciones, ilustraciones o adaptaciones recientes. Si una descripción se apoya
  en una edición concreta, comprueba antes que esa edición está en dominio público.

Las fuentes abiertas, como [Wikidata](https://www.wikidata.org/) (CC0), sirven para localizar
criaturas y fuentes. Las reglas completas están en la
[guía de estilo](../../editorial/guia-de-estilo.md#licencia-limpia-de-los-materiales).

## Amplía el canon o crea tu propio mundo

Puedes añadir criaturas y regiones a Confluencia o sustituirla por un mundo propio. Hay una
condición: **las prácticas del curso están escritas para el canon**. Si lo cambias, adaptar las
prácticas es responsabilidad tuya, y el curso no ofrece versiones alternativas. A partir del
[Módulo 3 de la Parte I](../../curso/01-usar-la-ia/03-prompting-de-usuario/README.md), las prácticas
que dependen de nombres, fichas o datos concretos del canon te lo avisan con un recuadro.

Para hacerlo con ayuda de un chatbot:

1. **Elige la tradición.** Para ampliar Confluencia, empieza por una tradición mitológica o
   folclórica que aún no tenga región. Para crear tu mundo, decide antes qué tradiciones lo
   inspiran.
2. **Pide candidatas con su fuente.** Pide al chatbot criaturas de esa tradición, y para cada una,
   el texto antiguo o el folclore donde aparece.
3. **Comprueba cada fuente.** Los chatbots pueden inventarse criaturas, rasgos y citas que suenan
   convincentes. No incorpores nada que no hayas encontrado en la fuente.
4. **Pasa el filtro del canon.** Descarta lo que no cumple las reglas de
   [Qué no entra en el canon](#qué-no-entra-en-el-canon).
5. **Mantén el formato.** Describe cada región como en la descripción ampliada y crea la ficha de cada
   criatura con la [plantilla](criaturas/_plantilla.md), para que tu versión siga sirviendo en las
   prácticas.

En la Parte I aprendes a hacer esto con más técnica: en el
[Módulo 3](../../curso/01-usar-la-ia/03-prompting-de-usuario/README.md) creas *prompts* que generan
fichas de criaturas, y en el [Módulo 4](../../curso/01-usar-la-ia/04-agentes-desde-el-usuario/README.md)
usas un agente para escribir la guía completa del mundo, con la
[plantilla de la guía](guia/_plantilla.md). En el
[Módulo 5](../../curso/01-usar-la-ia/05-automatizacion-sin-codigo/README.md) automatizas la revisión
de las propuestas de criatura con las reglas de [Qué no entra en el canon](#qué-no-entra-en-el-canon).
