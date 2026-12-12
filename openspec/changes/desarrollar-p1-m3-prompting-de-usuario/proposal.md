# Propuesta: desarrollar el Módulo 3 de la Parte I, "Prompting de usuario"

## Por qué

El Módulo 2 enseñó qué funciones tiene un *chatbot*, y su práctica dejó al alumno con un asistente
configurado con unas instrucciones escritas casi por intuición. El Módulo 3 le da el método para
escribir y mejorar *prompts* de forma sistemática. Es también el módulo que tiene que fijar el
formato de la ficha de criatura de *El Bestiario*, aplazado desde el primer change, porque las
Partes III y IV construyen sus datos a partir de ella y el autor quiere llegar pronto a esas partes.

## Qué cambia

- El módulo "Prompting de usuario" pasa a tener **10 lecciones en un orden fijo**, del 01 al 10:
  una visión de conjunto de la anatomía de un *prompt*, una lección por cada pieza (rol y tarea,
  contexto, ejemplos y formato de salida), la iteración, los errores comunes, la biblioteca personal
  de *prompts*, la práctica y el repaso.
- Todas las lecciones son de concepto (`estable`). El módulo no necesita pares de concepto y
  herramienta: las técnicas valen para cualquier *chatbot*, y los menús ya están en el Módulo 2.
- La **práctica**, al final del módulo, construye una biblioteca de *prompts* reutilizables. Incluye
  la plantilla que genera fichas de criaturas de *El Bestiario* y la prueba con una criatura nueva,
  siguiendo los pasos para ampliar el canon. Es la primera práctica con el aviso "Si trabajas con tu
  propio mundo...".
- **Ficha de criatura.** Se fija su formato: un fichero por criatura con datos estructurados, que
  incluyen atributos de juego y el nivel de desafío, y una descripción fiel a la fuente. Se crean
  las fichas de todas las criaturas del canon, que serán el punto de partida de los datos de las
  Partes III y IV.
- **Piloto ligero.** Se mide con fichas por lección y formularios de los lectores, pero sin revisión
  temprana que bloquee: se redacta el módulo completo y se revisa al final. Las tareas del autor se
  anotan en `manual-tasks.md`.

## Capacidades

### Nuevas capacidades

- `proyecto-el-bestiario`: los materiales de *El Bestiario* que usan las prácticas y los datos del
  curso. Empieza con el formato de la ficha de criatura y las fichas del canon. Las Partes III y IV
  añadirán aquí sus conjuntos de datos.

### Capacidades modificadas

- `parte-1-usar-la-ia`: el requisito "Módulo Prompting de usuario" pasa a nivel de lección, con la
  lista ordenada, la práctica al final y la ficha de criatura como resultado de la práctica.

## Impacto

- `curso/01-usar-la-ia/03-prompting-de-usuario/`: las 10 lecciones y el `README.md` del módulo, con su
  lista, sus términos clave y la sección "Código" sin código.
- `proyectos/el-bestiario/`: la plantilla de ficha de criatura, una ficha por criatura del canon y el
  `README.md` actualizado para enlazarlas.
- `curso/glosario.md`: los términos nuevos del módulo.
- `editorial/guia-de-estilo.md`: la ficha de criatura como material del canon.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del
  autor de este módulo.

**Fuera de alcance:**

- Los Módulos 4 a 6 de la Parte I, cada uno en su propio change.
- El *prompt engineering* programático, con API, plantillas en código y evaluación automática
  (Parte V).
- Las técnicas que dependen de un producto concreto, como sus asistentes guardados o sus
  *skills*: se enlazan las lecciones del Módulo 2.
- El conjunto de datos completo de *El Bestiario*, con criaturas de fuentes abiertas, partidas y
  combates (Parte III). Este change solo fija la ficha y crea las del canon.
- Las tareas pendientes del change del Módulo 2, que siguen en ese change.
