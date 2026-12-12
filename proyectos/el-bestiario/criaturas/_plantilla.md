---
id: identificador-de-la-criatura   # minúsculas, sin tildes, separado por guiones; no cambia nunca
nombre: "Nombre de la criatura"     # el nombre que se muestra, con tildes
region: islas-aureas                # una de las regiones del canon (ver abajo)
tradicion:                          # TODO lo que va aquí sale de las fuentes
  origen: "Grecorromana"            # tradición mitológica o folclórica de origen
  fuentes:                          # textos antiguos o folclore donde aparece la criatura
    - "Autor, Obra, libro o canto"
  tipo: serpiente                   # valor cerrado (ver abajo)
  tamano: mediano                   # valor cerrado (ver abajo)
  habitat: [bosque]                 # lista de valores cerrados (ver abajo)
  comportamiento: hostil            # valor cerrado (ver abajo)
  rasgos: []                        # lista de valores cerrados (ver abajo); vacía si las fuentes no dan ninguno
juego:                              # TODO lo que va aquí es diseño del curso, no tradición
  fuerza: 5                         # 1 a 10
  agilidad: 5                       # 1 a 10
  astucia: 5                        # 1 a 10
  resistencia: 5                    # 1 a 10
  magia: 5                          # 1 a 10
  nivel_desafio: 10                 # 1 a 20, calculado con la fórmula de abajo
---

# Nombre de la criatura

Región: [Las Islas Áureas](../README.md#las-islas-áureas-tradición-grecorromana). Tradición: grecorromana.

## Descripción

Un párrafo que describe la criatura **solo con lo que dicen sus fuentes**. Si cuentas un episodio,
indica en qué obra aparece.

## Fuentes

- Autor, *Obra*, libro o canto.

Los atributos de juego y el nivel de desafío son decisiones de diseño del curso, no datos de la
tradición. Están explicados en la [plantilla de ficha](_plantilla.md).

<!--
Instrucciones de la plantilla. Copia este fichero como criaturas/<id>.md, rellénalo y borra este
comentario. El fichero de la plantilla empieza por "_" para que los programas que leen las fichas lo
ignoren.

DOS PARTES DE LOS DATOS

- "tradicion": lo que dicen las fuentes. Cada rasgo, el tipo, el tamaño y el hábitat tienen que poder
  comprobarse en las fuentes que cita la ficha. Si una fuente no permite decidir un campo, elige el
  valor más prudente y anótalo en el piloto del change o en la revisión de tu ficha.
- "juego": puntuaciones inventadas para jugar y para las prácticas de datos y Machine Learning. No se
  presentan nunca como datos de la tradición.

REGIONES (region)

islas-aureas, fiordos-grises, brumas-verdes, branas, bosques-de-abedul, islas-del-alba,
tierra-entre-rios. Si amplías el canon con una región nueva, añádela aquí y en el README del canon.

VALORES CERRADOS

- tipo: bestia, serpiente, dragon, ave, aracnido, hibrido, humanoide, gigante, espiritu, no-muerto.
  "hibrido" es una criatura hecha de partes de varios animales o de animal y persona.
- tamano: diminuto (cabe en una mano), pequeno (hasta un niño), mediano (como una persona),
  grande (como un caballo o un oso), enorme (más que una casa).
- habitat: cienaga, rio-lago, mar-costa, bosque, montana, cueva, cielo, hogar, ciudad, llanura,
  desierto, tumulo.
- comportamiento: hostil (ataca), territorial (ataca si se invade lo suyo), embaucador (engaña o
  atrae a sus víctimas), travieso (molesta sin buscar hacer daño), neutral, protector.
- rasgos:
  - Peligrosos: varias-cabezas, regeneracion, veneno, mirada-letal, aliento-toxico,
    aliento-de-fuego, fuerza-sobrehumana, arrastra-al-agua.
  - Otros: vuelo, velocidad, cambio-de-forma, cambio-de-tamano, atrae-a-sus-victimas, extravia,
    presagio-de-muerte, guarda-tesoros, teme-la-luz-del-sol, punto-debil.
  Si una criatura necesita un valor que no está, añádelo a esta lista antes de usarlo.

NIVEL DE DESAFÍO (nivel_desafio)

1. Fórmula orientativa:
   (fuerza + agilidad + astucia + resistencia + magia) x 0,3
   + tamaño (diminuto -2, pequeno -1, mediano 0, grande +1, enorme +2)
   + 1 por cada rasgo peligroso
   + 1 si el comportamiento es hostil
   Redondea y limita el resultado entre 1 y 20.
2. Ajuste a mano: como mucho 2 puntos arriba o abajo, cuando la fórmula no refleja lo peligrosa que
   es la criatura en sus fuentes. Por ejemplo, el basilisco sube 2 porque mata con solo mirar, y la
   bean sídhe baja 2 porque anuncia la muerte, pero no la causa.
-->
