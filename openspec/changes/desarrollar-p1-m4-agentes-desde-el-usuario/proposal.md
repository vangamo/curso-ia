# Propuesta: desarrollar el Módulo 4 de la Parte I, "Agentes desde el usuario"

## Por qué

Los Módulos 1 y 2 ya nombran al agente: la lección de herramientas (01-01-08), la investigación
profunda (01-02-11) y las tareas programadas (01-02-19) lo presentan y remiten al Módulo 4. El
Módulo 3 dejó al alumno con *prompts* y fichas de criatura listos para delegar trabajo más grande.
Falta el módulo que explique cómo trabaja un agente, cuándo darle autonomía y cómo reconocer que se
ha atascado. También es la base que la Parte VI retoma para construir agentes con código. El autor
quiere avanzar rápido hacia las Partes II y III, así que se repite el piloto ligero del Módulo 3.

## Qué cambia

- El módulo "Agentes desde el usuario" pasa a tener **17 lecciones en un orden fijo**, del 01 al 17,
  agrupadas en cuatro bloques: qué es un agente (01 a 04), tipos de agente (05 a 10), varios agentes y
  tareas largas (11 a 14) y cierre (15 a 17).
- **Concepto y herramienta.** Los tipos de agente (navegador, uso del ordenador y código) y los
  subagentes se presentan en pares, como en el Módulo 2: una lección de concepto (`teoria`, `estable`)
  y otra de herramienta (`herramienta`, `volatil`) con productos de varios proveedores. El resto de
  lecciones son de concepto.
- **Los dos bucles.** Dos lecciones separan el bucle interno (observar, razonar y actuar con
  herramientas) del bucle externo (planificar, revisar y decidir si repetir), con diagramas en
  Mermaid. Una lección se dedica a los fallos de los bucles, que es el objetivo del módulo.
- La **práctica**, al final del módulo, usa un agente que reparte el trabajo en subagentes, uno por
  región del canon, para escribir la guía del mundo de *El Bestiario*. Parte de la plantilla de
  ficha de criatura y de la biblioteca de *prompts* del Módulo 3. Se explica con un producto de
  pago que tenga subagentes, que es lo que el alumno encontrará en la práctica real.
- **Alternativa gratuita en una lección aparte.** La lección 16, opcional, hace la misma práctica sin
  plan de pago: el alumno hace de orquestador, con una conversación por región y otra para unirlas.
  La práctica principal la enlaza en su aviso de plan de pago, sin mezclar los dos caminos.
- **Plantilla de la guía.** Se añade a `proyectos/el-bestiario/` la estructura que debe tener la
  guía del mundo, para que los resultados de los alumnos se puedan comparar con el canon.
- **Piloto ligero**, como en el Módulo 3: fichas por lección, formularios de los Lectores A y E
  cuando lleguen y revisión final. Las tareas del autor, incluidos los esquemas de pantalla, se anotan
  en `manual-tasks.md`.

## Capacidades

### Nuevas capacidades

Ninguna.

### Capacidades modificadas

- `parte-1-usar-la-ia`: el requisito "Módulo Agentes desde el usuario" pasa a nivel de lección, con
  la lista ordenada, los pares de concepto y herramienta, la práctica de la guía y el límite con
  los módulos de agentes de la Parte VI.

## Impacto

- `curso/01-usar-la-ia/04-agentes-desde-el-usuario/`: las 17 lecciones, sus esquemas de pantalla
  (fichas para el autor) y el `README.md` del módulo, con su lista, sus términos clave y la sección
  "Código" sin código.
- `proyectos/el-bestiario/`: la plantilla de la guía del mundo y el `README.md` del canon, que la
  enlaza.
- `curso/glosario.md`: los términos nuevos del módulo. "Agente" y "Herramienta" ya existen y se
  enlazan.
- `piloto.md`, en la carpeta de este change, y `manual-tasks.md`, en la raíz, con las tareas del
  autor de este módulo.

**Fuera de alcance:**

- Los Módulos 5 y 6 de la Parte I, cada uno en su propio change. Las automatizaciones con
  disparadores son del Módulo 5, y los riesgos de privacidad y de uso, del Módulo 6.
- Construir agentes con código: ReAct, el diseño de herramientas, el estado, MCP y los patrones
  multiagente (Parte VI, Módulos 10 a 12). La seguridad de los agentes, como la inyección de
  *prompt*, se nombra desde el punto de vista del usuario y se enlaza la Parte VI, Módulo 13.
- La guía del mundo completa como material del curso: cada alumno escribe la suya y el repositorio
  solo guarda su plantilla.
- Las tareas pendientes de los changes de los Módulos 2 y 3, que siguen en esos changes y en
  `manual-tasks.md`.
