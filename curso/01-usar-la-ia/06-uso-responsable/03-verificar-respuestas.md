---
id: 01-06-03
titulo: 'Verificar respuestas'
parte: 01
modulo: 06
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-07]
volatilidad: estable
revisado: 2026-12
---

# Verificar respuestas

## Qué vas a aprender

- Un método en cuatro pasos para verificar lo que te responde un asistente.
- Cómo decidir cuánto verificar según lo que está en juego.
- Por qué preguntar al mismo modelo, o a otro, no es verificar.

## La idea clave

Verificar no es releer la respuesta: es comprobar sus afirmaciones fuera del modelo. Separa lo que se puede
comprobar, quédate con lo que importa, búscalo en fuentes independientes y comprueba que las fuentes que
cita el modelo existen y dicen lo que él dice.

## Explicación

En la lección sobre [alucinaciones](../01-que-es-la-ia-hoy/07-alucinaciones.md) viste por qué un modelo
puede inventarse datos que suenan convincentes, y una regla: cuanto más importa que un dato sea correcto,
más necesitas comprobarlo. Esta lección convierte esa regla en un método.

### El método en cuatro pasos

1. **Separa las afirmaciones comprobables.** Una respuesta mezcla datos (fechas, cifras, nombres, citas,
   leyes, "según tal estudio"), razonamientos y opiniones. Subraya los datos: son lo que puede ser falso.
   Una respuesta de diez líneas puede tener seis afirmaciones distintas.
2. **Decide cuáles importan.** No todas pesan igual. Pregúntate qué pasa si una es falsa. Si vas a tomar
   una decisión, publicar algo o enviárselo a alguien, las afirmaciones en las que te apoyas tienen que
   ser ciertas. Un detalle de color en un texto informal, no tanto.
3. **Compruébalas fuera del modelo.** Busca cada afirmación importante en una fuente que no dependa del
   modelo:
   - **la fuente primaria**, si existe: la ley en el boletín oficial, el estudio original, la web de la
     empresa, el texto antiguo;
   - si no, **varias fuentes independientes** que coincidan;
   - y haz **[lectura lateral](../../glosario.md#l)**: en lugar de quedarte en una página, abre otras
     pestañas para ver qué dicen otros de esa fuente y de ese dato.
4. **Comprueba las fuentes que cita el modelo.** Si la respuesta da enlaces, títulos o citas, ábrelos.
   Pueden pasar tres cosas: que la fuente no exista, que exista pero no diga eso, o que lo diga. Solo la
   tercera cuenta. Las funciones de búsqueda web del Módulo 2 ayudan, porque dan enlaces, pero también hay
   que abrirlos.

```mermaid
flowchart TD
    R["Respuesta del asistente"] --> S["1. Separa las afirmaciones<br/>comprobables"]
    S --> I{"2. ¿Importa<br/>si es falsa?"}
    I -->|No| U["Úsala con cautela"]
    I -->|Sí| F["3. Búscala en fuentes<br/>independientes del modelo"]
    F --> C["4. Abre las fuentes que cita<br/>y comprueba que dicen eso"]
    C --> V{"¿Se confirma?"}
    V -->|Sí| OK["Úsala"]
    V -->|No o no lo sé| NO["Quítala o márcala<br/>como no comprobada"]
```

### Cuánto verificar

Verificarlo todo siempre es imposible. Ajusta el esfuerzo a lo que está en juego:

- **Poco:** una idea para una receta, un borrador que vas a reescribir, una explicación para entender un
  tema por encima. Basta con que tenga sentido.
- **Medio:** algo que vas a compartir con otras personas o en lo que apoyas una decisión pequeña.
  Comprueba los datos principales.
- **Mucho:** salud, dinero, leyes, datos sobre personas reales, cualquier cosa que publiques con tu nombre.
  Comprueba cada afirmación importante en la fuente primaria o pregunta a un profesional.

### Lo que no es verificar

- **Preguntar al mismo modelo** "¿estás seguro?". Puede confirmar su error o cambiar de respuesta sin
  más motivo que tu duda. En los dos casos no sabes más que antes.
- **Preguntar a otro modelo.** Si dos modelos coinciden, puede ser porque aprendieron el mismo error de
  textos parecidos. Es una pista, no una comprobación.
- **Fiarte del tono.** Un modelo escribe con la misma seguridad cuando acierta que cuando se equivoca.

## Ejemplos

### En el proyecto conductor

Pides al asistente un párrafo sobre el origen del [kappa](../../../proyectos/el-bestiario/criaturas/kappa.md)
para la guía del mundo. La respuesta dice que el kappa aparece en el *Kojiki*, la crónica más antigua de
Japón, y cita un capítulo. Aplicas el método: la afirmación es comprobable e importa, porque la guía separa
lo que viene de la tradición de lo que es invención. La ficha del kappa solo cita el folclore japonés.
Buscas el capítulo en una traducción de dominio público y el kappa no está. La cita era inventada: la
quitas y te quedas con lo que dicen las fuentes de la ficha.

### En el mundo real

Un periodista pide a un asistente con búsqueda web cuántas personas usan la bicicleta para ir al trabajo
en su ciudad. La respuesta da una cifra y un enlace al ayuntamiento. Abre el enlace: el estudio existe,
pero la cifra es de cinco años antes y de otra ciudad de la misma provincia. Busca el estudio más reciente
en la web del ayuntamiento y usa ese dato.

### Contraejemplo o caso límite

Una estudiante pide al asistente que verifique un resumen que el propio asistente ha escrito. El asistente
contesta que todo es correcto. No ha verificado nada: ha vuelto a leer su propio texto con el mismo
conocimiento que tenía al escribirlo. La verificación tenía que hacerse fuera, con los apuntes y el libro
de la asignatura.

## Pruébalo

Pide a un asistente una respuesta de unas diez líneas sobre un tema que conozcas bien, con fechas, cifras
o nombres. Subraya las afirmaciones comprobables, elige las tres que más importan y compruébalas en
fuentes independientes, abriendo las que cite el asistente. Anota cuántas se confirman. Calcula unos 20
minutos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Verifica a fondo lo que vas a publicar, enviar o usar para decidir.
- Verifica siempre las citas, las leyes, las cifras y los datos sobre personas reales.

**Cuándo no:**

- No gastes tiempo en verificar un borrador que vas a reescribir o una idea para inspirarte.
- No cuentes como verificación preguntar al mismo modelo o a otro.

## Resumen

- Verificar es comprobar las afirmaciones fuera del modelo.
- Cuatro pasos: separar lo comprobable, decidir qué importa, buscarlo en fuentes independientes y abrir
  las fuentes citadas.
- El esfuerzo depende de lo que está en juego.
- Preguntar al mismo modelo o a otro no es verificar.

## Siguiente lección

[Sesgos visibles](04-sesgos-visibles.md)
