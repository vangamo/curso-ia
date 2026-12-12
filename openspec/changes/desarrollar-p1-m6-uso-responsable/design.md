# Diseño: desarrollar el Módulo 6 de la Parte I, "Uso responsable"

## Contexto

La motivación está en `proposal.md`, en la sección "Por qué". El punto de partida es este:

- **Módulos anteriores.** Los Módulos 1 a 5 están redactados. Los changes de los Módulos 2 a 5 siguen
  abiertos con tareas del autor, anotadas en `manual-tasks.md`. Este change no depende de ellas.
- **Promesas pendientes.** El borrador de "Para el siguiente change" del piloto del Módulo 5 mantiene
  la estimación de 7 a 8 lecciones de contenido, más la práctica y el repaso, y lista las promesas que
  los módulos anteriores dejan a este. También pide un par de concepto y herramienta para los
  controles de privacidad, porque son de producto.
- **Lo que ya está explicado:**
  - La lección 01-01-12 (impacto en la sociedad) ya presenta los temas del módulo a vista de pájaro:
    desinformación, sesgos, privacidad, propiedad intelectual y la respuesta regulatoria europea.
    Este módulo no los vuelve a presentar: los convierte en criterios que el alumno aplica.
  - La lección 01-01-07 (alucinaciones) ya da tres formas de reducirlas y la regla "cuanto más
    importa que un dato sea correcto, más necesitas comprobarlo".
  - Las lecciones 01-02-05 y 01-02-06 ya explican la memoria y las conversaciones temporales de
    ChatGPT, Claude, Gemini y Vibe (Mistral AI).
  - La lección 01-04-04 ya explica la inyección de *prompt* desde el punto de vista del usuario.
- **Glosario.** Ya tiene "Sesgo", "Alucinación", "Marca de agua", "*Deepfake*" y "Conversación
  temporal".
- **Partes posteriores.** La Parte III, Módulo 6, cubre el RGPD aplicado a la IA, la anonimización,
  una introducción al Reglamento Europeo de IA y las licencias. La Parte VII, Módulo 5, cubre la
  auditoría de sesgos, la conformidad con el reglamento y las políticas internas de uso de IA.
- **Licencias del propio curso.** La guía de estilo ("Licencia limpia de los materiales") explica por
  qué el curso usa solo materiales de dominio público o con licencia abierta. Es un caso práctico de
  propiedad intelectual que el módulo puede enlazar.

## Objetivos / Fuera de alcance

**Objetivos:**
- Redactar las 9 lecciones del módulo, organizadas por el momento en que el alumno toma la decisión:
  antes de compartir, al recibir y antes de publicar.
- Cumplir las promesas de los módulos anteriores y llevar sus enlaces a la lección concreta.
- Dejar al alumno una lista de comprobación que use de verdad.
- Medir el módulo con el piloto ligero, sin frenar la redacción.

**Fuera de alcance:**
- El detalle legal (artículos del RGPD o del Reglamento Europeo de IA) y las obligaciones de quien
  desarrolla sistemas, que son de las Partes III y VII.
- La seguridad de los sistemas de IA (Parte VI, Módulo 13).
- La asesoría legal.

## Decisiones

### 1. Nueve lecciones en cuatro bloques

| Lección | Tipo | Contenido |
| --- | --- | --- |
| **Lo que compartes** | | |
| 01 Qué no compartir con un asistente | `teoria` | Qué pasa con lo que escribes o subes: se guarda, puede usarse para entrenar y puede leerlo una persona. Cuatro categorías que no conviene compartir: datos personales tuyos y de otros, datos especialmente sensibles (salud, ideología, datos de menores), información confidencial de tu empresa, y credenciales y claves. Alternativas: anonimizar, resumir, inventar datos de ejemplo, usar el plan de empresa. La regla de la lección 01-02-05, ampliada. Enlaza 01-04-04, por lo que un agente lee, y 01-05-03, por lo que sale de un flujo |
| 02 Los controles de privacidad en los chatbots de hoy | `herramienta` | Dónde se decide si tus conversaciones se usan para entrenar, cuánto tiempo se guardan, cómo borrarlas y exportarlas, y qué cambia en los planes de empresa. Productos: los del Módulo 2. Enlaza 01-02-06 para la memoria y las conversaciones temporales |
| **Lo que recibes** | | |
| 03 Verificar respuestas | `teoria` | Un método en cuatro pasos: separar las afirmaciones comprobables, decidir cuáles importan, comprobarlas fuera del modelo (fuentes primarias, lectura lateral) y comprobar que las fuentes citadas existen y dicen lo que el modelo afirma. Cuánto verificar según lo que está en juego. Por qué preguntar al mismo modelo, o a otro, no es verificar. Diagrama en Mermaid |
| 04 Sesgos visibles | `teoria` | Cómo se ven los sesgos en el texto (estereotipos, una sola perspectiva, peor calidad en otras lenguas) y en las imágenes (quién aparece por defecto en "un médico" o "una familia"). La prueba del cambio: cambiar un rasgo de la persona en la petición y comparar. Qué hacer: pedir otra perspectiva, corregir, no usarlo para decidir sobre personas. Enlaza la Parte VII |
| 05 Delegar sin perder práctica | `teoria` | La pérdida de práctica que anunció 01-01-11 y la confianza excesiva en la máquina (sesgo de automatización): aceptar sin leer porque casi siempre acierta. Señales para reconocerlas. Qué seguir haciendo sin IA: lo que necesitas saber para revisar lo que hace la IA |
| **Lo que publicas** | | |
| 06 Propiedad intelectual del contenido generado | `teoria` | Nociones generales: en la Unión Europea, la protección exige por lo general una creación humana, así que lo generado sin aportación propia puede no ser de nadie; lo que dicen las condiciones del servicio; el riesgo de reproducir obras, imitar a artistas vivos o usar personajes protegidos (la promesa de 01-02-15); el dominio público como terreno seguro, con el caso del propio curso. Sin asesoría legal. Enlaza la Parte III |
| 07 Transparencia: cuándo decir que usas IA | `teoria` | Criterios: quién lo recibe y qué espera, cuánto ha aportado la IA, y qué exigen la ley, la empresa o el centro educativo. Formas de decirlo, de una nota al pie a una sección "cómo se hizo". La obligación europea de advertir del contenido generado o manipulado, ya presentada en 01-01-12, desde el lado de quien publica. Las marcas de agua y los metadatos de origen, que no sustituyen al aviso |
| **Cierre** | | |
| 08 Crea tu lista de comprobación | `practica` | Ver la decisión 3 |
| 09 Repaso | `practica` | Con `editorial/plantilla-repaso.md` |

- *Alternativa descartada:* una lección propia sobre la ley (RGPD y Reglamento Europeo de IA). Sería
  una versión reducida de la Parte III. Las lecciones 01, 06 y 07 dicen lo que el usuario necesita y
  enlazan la Parte III.
- *Alternativa descartada:* un par de concepto y herramienta también para la transparencia (las
  etiquetas de contenido generado de cada plataforma). Las plataformas cambian sus avisos y la
  lección perdería el foco en el criterio, que es lo estable.
- *Alternativa descartada:* juntar las lecciones 03 y 05. Verificar es un método; la pérdida de
  práctica es un hábito que se pierde. Juntas pasarían del máximo de palabras.

### 2. Par de concepto y herramienta en la privacidad

Se aplica la decisión 1 del diseño del Módulo 2:

- **La 01 (concepto)** no nombra productos.
- **La 02 (herramienta)** usa los cuatro *chatbots* del Módulo 2: ChatGPT (OpenAI), Claude
  (Anthropic), Gemini (Google) y Vibe (Mistral AI, Francia), para que el alumno los reconozca. Lleva:
  - una tabla con dónde se desactiva el uso para entrenar, cuánto se guardan las conversaciones,
    cómo se borran y exportan, y qué cambia en los planes de empresa;
  - un esquema de pantalla como máximo;
  - un "Pruébalo" corto: revisar sus propios ajustes;
  - enlaces a la ayuda oficial.

  Los datos se comprueban en la ayuda oficial al redactar y quedan con la fecha en `revisado`.

### 3. Práctica al final: tu lista de comprobación

La práctica va al final, porque reúne todo el módulo. Sus `prerrequisitos` son las lecciones 01, 03,
04, 06 y 07. Tiene cuatro pasos:

1. **Parte de la lista base.** La lección da una lista base con tres apartados, de tres a cinco
   preguntas de sí o no cada uno, sacadas de las lecciones:
   - antes de compartir;
   - antes de usar una respuesta;
   - antes de publicar.
2. **Adáptala.** El alumno quita lo que no le aplica y añade lo propio de su trabajo o de su vida: la
   política de su empresa o su centro, los datos que maneja y los sitios donde publica. Una lista que
   no cabe en una pantalla no se usa.
3. **Aplícala a un caso real.** Por defecto, la guía del mundo de *El Bestiario* que escribió en el
   Módulo 4, antes de publicarla:
   - comprobar los datos de `tradicion` con las fuentes;
   - revisar cómo describe cada región;
   - comprobar que las imágenes no imitan a un ilustrador vivo;
   - añadir una nota de cómo se hizo.

   Si no hizo la guía, aplica la lista a un trabajo propio. Anota qué cambió al aplicarla.
4. **Ponla donde la verás.** Guarda la lista en su biblioteca de *prompts* (01-03-08) o en las
   instrucciones personalizadas de su asistente (01-02-03 y 01-02-22), para que se la recuerde.

Lleva el recuadro "En tu empresa, esto es..." (una política de uso de IA de equipo, que la Parte VII
trata a fondo) y el aviso "Si trabajas con tu propio mundo...", porque el caso por defecto usa la
guía del canon.

### 4. Enlaces de los módulos anteriores

Cada enlace al `README.md` del Módulo 6 pasa a la lección que cumple su promesa:

| Lección que enlaza | Promesa | Lección del Módulo 6 |
| --- | --- | --- |
| 01-01-00, 01-02-02, 01-02-05, 01-02-09, 01-02-21 | Qué información no compartir y qué permite la política del servicio | 01 (y 02 si habla de ajustes) |
| 01-01-07 | Verificar respuestas de forma sistemática | 03 |
| 01-01-11 | La pérdida de práctica | 05 |
| 01-01-12 | Verificar y ser transparente; sesgos visibles; qué no compartir; contenido generado | 03 y 07; 04; 01; 06 |
| 01-02-15 | Imágenes de personas reales y "al estilo de" | 06 |
| 01-04-04 | Qué datos no compartir con un agente | 01 |
| 01-05-03, 01-05-09 | Criterios de privacidad de los datos de un flujo | 01 |

Solo cambia el destino del enlace. Si el texto de la lección anterior dice "Módulo 6", se deja, porque
la lección sigue estando en ese módulo. La comprobación de enlaces lo verifica.

### 5. Contenido legal

- Las lecciones 01, 06 y 07 dan nociones generales para un usuario de la Unión Europea, en
  coherencia con el resto del curso, que cita el RGPD y el reglamento europeo. Avisan de que en otros
  países las reglas cambian.
- No citan artículos ni fechas de aplicación: eso caduca y es de la Parte III. Por eso pueden ser
  `estable`.
- Cada afirmación legal se comprueba al redactar en una fuente oficial (EUR-Lex, la Agencia Española
  de Protección de Datos, la Oficina Europea de Propiedad Intelectual u organismos equivalentes) y se
  anota la fuente en la ficha de `piloto.md`.
- Ninguna lección se presenta como asesoría legal. Cuando la respuesta depende del caso, dicen que
  hay que consultar la política de la empresa o a un profesional.

### 6. Ejemplos de las lecciones

"En el proyecto conductor" usa *El Bestiario* en cada lección:

- **01:** no pegar los datos de contacto de las personas que prueban las partidas.
- **03:** verificar una afirmación de `tradicion` que suena bien, con las fuentes de la ficha.
- **04:** cómo describe el modelo las regiones no europeas del canon, o a quién dibuja como "un
  héroe".
- **05:** escribir siempre las fichas con IA y perder la capacidad de juzgar una fuente.
- **06:** pedir la portada de la guía "al estilo de" un ilustrador vivo.
- **07:** la nota "cómo se hizo" de la guía.

"En el mundo real" usa casos de trabajo y de estudio.

### 7. Diagramas y esquemas

- **Diagrama en Mermaid** del método de verificación (03), que escribe Claude.
- **Un esquema de pantalla** en la lección 02, con el ajuste de uso para entrenar de uno de los
  *chatbots*. Claude prepara su ficha en `piloto.md` y el autor lo dibuja.

### 8. Piloto ligero

Lo eligió el autor en el Módulo 3 y se repite como en los Módulos 4 y 5:

- **Ficha por lección**, con la plantilla del Módulo 5. Se añade una fila, "Fuentes legales
  comprobadas", que solo aplica a las lecciones 01, 06 y 07.
- **Sin revisión temprana.** Los formularios de los Lectores A y E se copian en `piloto.md` cuando
  lleguen.
- **Revisión final** con las reglas de decisión del Módulo 5. La última fila cambia: "Ningún lector
  aplica su lista a un caso real o la deja de usar en una semana → Revisar la lista base y el paso 4
  de la práctica".
- **Tareas del autor** en `manual-tasks.md`, con el identificador `01-06-LL`:
  - una por lección y lector, para entregar y recoger formularios;
  - una por lección, para la revisión del autor;
  - una para el esquema;
  - una para revisar las afirmaciones legales.

### 9. Términos del glosario previstos

Dato personal, lectura lateral, sesgo de automatización y dominio público, entre otros. "Sesgo",
"Alucinación", "Marca de agua", "*Deepfake*" y "Conversación temporal" ya existen: se enlazan en su
primera aparición del módulo y se amplía su definición solo si se queda corta, sin contradecirla.

### 10. Sin código

Como los Módulos 2 a 5, el módulo no tiene programas. La sección "Código" del `README.md` del módulo
dice que no tiene código y deja de enlazar la carpeta vacía de `codigo/`.

## Riesgos / Compromisos

- [Afirmaciones legales que no son exactas o que cambian] → Nociones generales, sin artículos ni
  fechas, comprobadas en fuentes oficiales, con su fuente en la ficha y una tarea del autor para
  revisarlas. Lo que cambia con frecuencia, como las condiciones de cada servicio, va en la lección de
  herramienta.
- [Tono de sermón] → Cada lección parte de una decisión práctica del alumno y termina en un criterio
  que puede aplicar ("Cuándo sí / cuándo no"), no en una lista de prohibiciones.
- [Repetir 01-01-12] → Esa lección presenta los problemas y este módulo da los criterios para actuar.
  El escenario "Sin repetir los Módulos 1 a 5" se revisa en cada lección.
- [Adelantar las Partes III y VII] → El escenario "Primera pasada del hilo de ética" limita el detalle
  legal y la medición de sesgos.
- [Lista de comprobación que no se usa] → El paso 4 de la práctica la pone donde el alumno trabaja, y
  la regla de decisión nueva lo mide.
- [Editar lecciones de changes ya archivados (Módulo 1)] → Solo cambia el destino de los enlaces, sin
  tocar los requisitos de esos módulos.

## Plan de migración

1. Crear `piloto.md` y la sección del Módulo 6 en `manual-tasks.md`; cambiar la sección "Código" del
   `README.md` del módulo.
2. Redactar las lecciones 01 a 09, con la ficha del esquema, el `README.md` del módulo y los términos
   del glosario.
3. Cambiar los enlaces de los Módulos 1 a 5 a las lecciones concretas.
4. Revisión final cuando lleguen los formularios y "Para el siguiente change", que cierra la Parte I.
5. Archivar el change, después de los changes de los Módulos 2 a 5 si siguen abiertos.
