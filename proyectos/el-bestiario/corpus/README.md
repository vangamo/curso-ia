# Corpus de mitologías de *El Bestiario*

Nueve obras de dominio público, de las siete tradiciones del canon de *El Bestiario*. Son los textos
que procesa con Spark la lección
[Procesa un corpus de texto con Spark](../../../curso/03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark.md)
(Parte III, Módulo 2).

| Fichero | Obra | Tradición | Región del canon | Idioma | Tamaño | Palabras |
| --- | --- | --- | --- | --- | --- | --- |
| `iliada.txt` | Homero, *La Ilíada* | grecorromana | Islas Áureas | castellano | 1060 KB | 182.183 |
| `odisea.txt` | Homero, *La Odisea* | grecorromana | Islas Áureas | castellano | 990 KB | 172.252 |
| `edda-poetica.txt` | *The Poetic Edda* | nórdica | Fiordos Grises | inglés | 910 KB | 156.207 |
| `leyendas-del-sur-de-irlanda.txt` | T. Crofton Croker, *Fairy Legends and Traditions of the South of Ireland* | celta | Brumas Verdes | inglés | 457 KB | 83.210 |
| `folklore-asturiano.txt` | Aurelio de Llano, *Del folklore asturiano* | norte peninsular | Brañas | castellano | 377 KB | 68.638 |
| `cuentos-rusos.txt` | *Russian Fairy Tales* | eslava | Bosques de Abedul | inglés | 718 KB | 129.372 |
| `kwaidan.txt` | Lafcadio Hearn, *Kwaidan* | japonesa | Islas del Alba | inglés | 204 KB | 35.683 |
| `cuentos-japoneses.txt` | Yei Theodora Ozaki, *Japanese Fairy Tales* | japonesa | Islas del Alba | inglés | 367 KB | 70.622 |
| `gilgamesh.txt` | *An Old Babylonian Version of the Gilgamesh Epic* | mesopotámica | Tierra entre Ríos | inglés | 221 KB | 37.433 |

En total, 5,4 MB.

El fichero [`indice.csv`](indice.csv) tiene esta misma tabla para los programas: el fichero, el
título, la región y el idioma de cada obra.

## Por qué estas obras

Para cada tradición se buscó primero una traducción al castellano de dominio público. Solo la hay
para la tradición grecorromana (las traducciones de Luis Segalá) y para el norte de la península, cuyo
folclore se recogió directamente en castellano. Para las demás, el texto es una traducción o una
recopilación en inglés. Que haya dos idiomas es parte de la práctica: cada idioma tiene sus palabras
vacías y sus nombres para las criaturas.

No todas las criaturas del canon aparecen en estos textos, y algunas aparecen con otro nombre (por
ejemplo, *banshee* o *phooka*). También es parte de la práctica.

## Dominio público

Una obra entra en el corpus solo si está en dominio público **en España y en Estados Unidos**:

- **En España**, los derechos de un autor o traductor que murió antes de 1987 duran hasta 80 años
  después de su muerte. Para las obras sin autor conocido, 80 años desde su publicación.
- **En Estados Unidos**, una obra publicada antes de 1931 es hoy de dominio público.

| Obra | Autor o traductor (muerte) | Edición | España | Estados Unidos |
| --- | --- | --- | --- | --- |
| *La Ilíada* | Homero; trad. Luis Segalá y Estalella (1938) | Barcelona, Montaner y Simón, 1908 | Desde 2019 | Publicada en 1908 |
| *La Odisea* | Homero; trad. Luis Segalá y Estalella (1938) | Barcelona, Montaner y Simón, 1910 | Desde 2019 | Publicada en 1910 |
| *The Poetic Edda* | trad. Henry Adams Bellows (1939) | Nueva York, The American-Scandinavian Foundation, 1923 | Desde 2020 | Publicada en 1923 |
| *Fairy Legends and Traditions of the South of Ireland* | Thomas Crofton Croker (1854) | Filadelfia, Lea and Blanchard, 1844 | Sí | Publicada en 1844 |
| *Del folklore asturiano* | Aurelio de Llano Roza de Ampudia (1936) | Madrid, Voluntad, 1922 | Desde 2017 | Publicada en 1922 |
| *Russian Fairy Tales* | trad. William Ralston Shedden Ralston (1889) | Nueva York, Hurst & Co., 1872 | Sí | Publicada en 1872 |
| *Kwaidan* | Lafcadio Hearn (1904) | 1904; nota del autor fechada en Tokio, enero de 1904 | Sí | Publicada en 1904 |
| *Japanese Fairy Tales* | Yei Theodora Ozaki (1932), a partir de la versión de Sazanami Iwaya (1933) | Prefacio fechado en Tokio, 1908 | Desde 2014 | Publicada en 1908 |
| *An Old Babylonian Version of the Gilgamesh Epic* | Morris Jastrow (1921) y Albert T. Clay (1925) | New Haven, Yale University Press, 1920 | Sí | Publicada en 1920 |

Lo que **no** está en el corpus, por no ser de dominio público o por ser de otras personas:

- el prólogo de Ramón Menéndez Pidal a *Del folklore asturiano*: Menéndez Pidal murió en 1968, así
  que su texto no será de dominio público en España hasta 2049. El fichero empieza en "A los
  lectores", del propio Llano;
- las notas de transcripción y del digitalizador que los voluntarios del Proyecto Gutenberg
  añadieron a *La Ilíada*, *La Odisea*, *Russian Fairy Tales* y *Kwaidan*;
- la introducción sin firmar de *Kwaidan*: no se sabe quién la escribió. El fichero empieza en la
  nota del propio Hearn;
- la cabecera, la licencia y la marca del Proyecto Gutenberg. Sus condiciones permiten redistribuir
  el texto de dominio público sin ellas.

Las licencias en general se explican en el
[Módulo 6 de la Parte III](../../../curso/03-datos/06-privacidad-legislacion-y-propiedad-intelectual/README.md).

## De dónde sale cada texto

- **Proyecto Gutenberg**, desde su espejo `gutenberg.pglaf.org` (su política pide que los programas
  no descarguen de la web principal): libros 57654 (*La Ilíada*), 58221 (*La Odisea*), 73533 (*The
  Poetic Edda*), 39752 (Croker), 22373 (Ralston), 1210 (*Kwaidan*), 4018 (Ozaki) y 11000
  (Gilgamesh).
- **Internet Archive**: el texto reconocido del escaneo de *Del folklore asturiano* que hizo la
  Universidad de Toronto (`delfolkloreastur00llanuoft`). Es un texto de OCR y conserva sus errores:
  letras confundidas ("ij" o "p" por "y"), cabeceras de página y números sueltos. No se han corregido
  a mano.

El programa
[`descargar_corpus.py`](../../../codigo/03-datos/02-big-data-hadoop-y-spark/09-procesa-un-corpus-de-texto-con-spark/descargar_corpus.py)
descarga cada obra, comprueba que el fichero es el mismo que se eligió (por su SHA-256), quita lo
que no es de la obra y escribe estos ficheros y `indice.csv`. Comprobado el 14-12-2026: ejecutarlo de
nuevo deja el corpus igual.

---

[*El Bestiario*](../README.md)
