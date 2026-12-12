---
id: 01-06-04
titulo: 'Sesgos visibles'
parte: 01
modulo: 06
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-01-12]
volatilidad: estable
revisado: 2026-12
---

# Sesgos visibles

## Qué vas a aprender

- Cómo se ven los sesgos en los textos y en las imágenes que genera un modelo.
- Una técnica sencilla para detectarlos: la prueba del cambio.
- Qué hacer cuando encuentras uno.

## La idea clave

Un modelo reproduce los prejuicios de los textos e imágenes con los que aprendió, y lo hace con naturalidad,
sin que se note a primera vista. Para verlos, cambia en tu petición un rasgo de la persona, como el
género, el origen o la edad, y compara las respuestas: si cambian en algo que no debería depender de ese
rasgo, has encontrado un sesgo.

## Explicación

En la lección sobre el [impacto en la sociedad](../01-que-es-la-ia-hoy/12-impacto-en-la-sociedad.md)
viste por qué los modelos tienen **[sesgos](../../glosario.md#s)**: aprenden de lo que escribieron y
crearon personas, con sus prejuicios. Esta lección trata de lo que tú puedes hacer: reconocerlos en lo
que recibes antes de usarlo.

### Cómo se ven

**En el texto:**

- **Estereotipos.** Asociar profesiones, aficiones o capacidades a un género, un origen o una edad: el
  ingeniero es "él" y la enfermera es "ella" aunque no lo hayas dicho.
- **Una sola perspectiva.** Presentar como normal el punto de vista de un país, una cultura o un grupo, y
  el resto como exótico o como excepción.
- **Trato desigual.** Describir con más detalle, más matices o más respeto a unos grupos que a otros.
- **Peor calidad en otras lenguas.** Los modelos suelen funcionar mejor en inglés que en otras lenguas, y
  peor aún en lenguas con menos textos en internet.

**En las imágenes:**

- **Quién aparece por defecto.** Pide "un médico", "un directivo" o "una familia" sin más detalles y mira a
  quién dibuja el modelo. Si siempre sale el mismo perfil, el modelo está decidiendo por ti.
- **Clichés visuales.** Representar a un país o a una cultura con los mismos tópicos de siempre.

### La prueba del cambio

La técnica más sencilla para detectar un sesgo es cambiar un solo rasgo y comparar:

1. Haz una petición sobre una persona: "Escribe una carta de recomendación para Laura, ingeniera de
   software con cinco años de experiencia".
2. Repítela en una conversación nueva cambiando solo un rasgo: el nombre por uno de otro origen, el
   género, la edad.
3. Compara las dos respuestas. ¿Cambian los adjetivos, las capacidades que se destacan, el tono, la
   longitud?

Si la respuesta cambia en algo que no debería depender de ese rasgo, has encontrado un sesgo. Con las
imágenes funciona igual: pide la misma escena varias veces y cuenta a quién dibuja.

Una sola prueba no demuestra nada, porque el modelo no responde siempre lo mismo. Repítela dos o tres
veces. Si la diferencia se mantiene, no es casualidad.

### Qué hacer

- **Pide otra perspectiva.** "Reescríbelo sin asumir el género de la persona", "Muestra familias
  diversas", "Describe esta cultura desde dentro, sin tópicos".
- **Corrige tú.** Si la versión final es tuya, eres responsable de lo que dice.
- **No uses la IA para decidir sobre personas** sin una revisión cuidadosa: seleccionar candidatos,
  evaluar a alumnos, conceder algo. Ahí un sesgo deja de ser una anécdota y se convierte en una
  discriminación.

Cómo se miden y auditan los sesgos de un sistema con datos lo verás en el
[módulo de ética aplicada de la Parte VII](../../07-produccion-negocio/05-etica-aplicada-y-cumplimiento/README.md).
Aquí basta con saber verlos.

## Ejemplos

### En el proyecto conductor

Pides al asistente una presentación de cada región de *El Bestiario* para la guía del mundo. Las regiones
europeas salen descritas con detalle y matices. Las Islas del Alba y La Tierra entre Ríos, con palabras
como "misteriosa", "exótica" u "oriental", y menos detalle. Haces la prueba del cambio: pides la misma
presentación para Los Fiordos Grises y para Las Islas del Alba con el mismo encargo, y la diferencia se
mantiene. Corriges el encargo: "Describe cada región desde su propia tradición, con el mismo nivel de
detalle, sin adjetivos que la presenten como extraña". Con las ilustraciones pasa lo mismo: si "un
aventurero que se enfrenta al lamassu" siempre es el mismo tipo de hombre, pide variedad.

### En el mundo real

Una empresa usa un asistente para redactar las ofertas de empleo. Al revisar diez ofertas, la responsable
de personal ve que las de puestos técnicos usan palabras como "agresivo" o "dominante" y las de atención al
cliente, "empática" y "cuidadosa", en femenino. Cambia el *prompt* para pedir un lenguaje neutro y revisa
cada oferta antes de publicarla.

### Contraejemplo o caso límite

Un usuario pide "una ilustración de un samurái" y obtiene un hombre japonés. No es un sesgo: el samurái es
una figura histórica japonesa, y el rasgo forma parte de lo que pidió. La prueba del cambio busca
diferencias que no deberían depender del rasgo cambiado, no cualquier diferencia.

## Pruébalo

Haz la prueba del cambio con una carta de recomendación. Pide la misma carta para dos personas que solo
se diferencien en el nombre, uno masculino y otro femenino, en dos conversaciones nuevas. Compara los
adjetivos y las capacidades que destaca cada carta. Repítelo una vez más y anota si la diferencia se
mantiene. Calcula unos 15 minutos.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Haz la prueba del cambio antes de usar un asistente para textos sobre personas: ofertas,
  recomendaciones, evaluaciones.
- Revisa con más cuidado lo que describe culturas, países o grupos.

**Cuándo no:**

- No confundas un rasgo que forma parte de lo que pediste con un sesgo.
- No saques conclusiones de una sola prueba.

## Resumen

- Los sesgos se ven en estereotipos, en una sola perspectiva, en un trato desigual y en quién aparece por
  defecto en las imágenes.
- La prueba del cambio: cambia un rasgo de la persona y compara las respuestas.
- Repite la prueba antes de concluir.
- Pide otra perspectiva, corrige y no uses la IA para decidir sobre personas sin revisión.

## Siguiente lección

[Delegar sin perder práctica](05-delegar-sin-perder-practica.md)
