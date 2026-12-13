---
id: 02-03-15
titulo: "Repaso: Entorno de desarrollo"
parte: 02
modulo: 03
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-03-01, 02-03-02, 02-03-03, 02-03-04, 02-03-05, 02-03-06, 02-03-07, 02-03-08, 02-03-09, 02-03-10, 02-03-11, 02-03-12, 02-03-13, 02-03-14]
volatilidad: estable
revisado: 2026-12
---

# Repaso: Entorno de desarrollo

## Qué vas a repasar

- [La línea de comandos](01-la-linea-de-comandos.md): la terminal, la *shell*, las rutas y las órdenes
  básicas en PowerShell y en bash.
- [Control de versiones con Git](02-control-de-versiones-con-git.md): instantáneas, historial y las
  tres zonas de Git.
- [Commits e historial](03-commits-e-historial.md): `status`, `add`, `commit`, `diff`, `log` y
  `.gitignore`.
- [Ramas y fusiones](04-ramas-y-fusiones.md): trabajar aparte, fusionar y resolver conflictos.
- [Repositorios remotos y *pull requests*](05-repositorios-remotos-y-pull-requests.md): `clone`,
  `push`, `pull` y la revisión de código.
- [GitHub y sus alternativas hoy](06-github-y-sus-alternativas-hoy.md): plataformas, la CLI `gh` y la
  detección de secretos.
- [El editor y la depuración](07-el-editor-y-la-depuracion.md): puntos de ruptura, paso a paso e
  inspección de variables.
- [VS Code y sus alternativas hoy](08-vs-code-y-sus-alternativas-hoy.md): el intérprete del entorno, el
  depurador y las pruebas en el editor.
- [Notebooks frente a scripts](09-notebooks-frente-a-scripts.md): celdas, núcleo y estado oculto.
- [HTTP, REST y JSON](10-http-rest-y-json.md): peticiones, respuestas y códigos de estado.
- [SDKs: lo que hacen por ti](11-sdks-lo-que-hacen-por-ti.md): qué resuelve un SDK y qué cuesta.
- [Secretos y variables de entorno](12-secretos-y-variables-de-entorno.md): `.env`, `.env.example` y
  qué hacer si una clave se filtra.
- [Desarrollo asistido por IA](13-desarrollo-asistido-por-ia.md): autocompletado, chat y agente, y un
  flujo de trabajo seguro.
- [Publica tu Bestiario en GitHub](14-publica-tu-bestiario-en-github.md): un repositorio propio, una
  función en una rama y una *pull request*.

## La idea clave

Programar no es solo escribir código: es poder ver qué ha cambiado, volver atrás, trabajar con otras
personas, encontrar errores y proteger las claves. La terminal, Git, el editor con su depurador, las
pruebas y las variables de entorno son las herramientas que lo hacen posible, y son también las que
hacen seguro trabajar con un asistente de IA.

## Pruébalo

Responde a estas preguntas sin mirar las lecciones. Después comprueba tus respuestas en la sección
[Soluciones](#soluciones), al final de esta lección.

1. Estás en `C:\cursos\curso-ia-avanzada\codigo` y escribes `cd ..\curso`. ¿En qué carpeta acabas? ¿Es
   una ruta relativa o absoluta?
2. Has cambiado tres ficheros, pero solo quieres guardar dos en el próximo commit. ¿Qué parte de Git te
   lo permite, y con qué orden eliges los ficheros?
3. Escribe un mensaje de commit mejor que "cambios" para un commit que corrige el nivel del trasgu en
   tus notas. ¿Qué orden usarías para ver qué cambió exactamente antes de guardarlo?
4. Al fusionar una rama, Git dice `CONFLICT (content): Merge conflict in notas.md`. ¿Qué ha pasado y
   cuáles son los tres pasos para resolverlo?
5. Intentas hacer `git push` y Git lo rechaza porque el remoto tiene commits que tú no tienes. ¿Qué
   haces?
6. Quieres alojar un proyecto privado de tu empresa en una plataforma, sin publicar el código. ¿Por qué
   no te sirve Codeberg? ¿Qué te ofrecen GitHub y GitLab en su lugar?
7. Un programa da un resultado equivocado sin lanzar ninguna excepción. ¿Qué herramienta usarías para
   encontrar el error, y qué harías con ella?
8. VS Code marca como error `import yaml`, pero `uv run python programa.py` funciona en la terminal. ¿Qué
   está pasando y cómo lo arreglas?
9. Un *notebook* funciona en tu equipo pero falla en el de otra persona con un `NameError`. ¿Cuál es la
   causa más probable y cómo lo habrías detectado antes de compartirlo?
10. Llamas a una API y recibes un código 429. ¿De qué familia es, qué significa y conviene reintentar?
    ¿Y con un 401?
11. Nombra tres cosas que hace un SDK por ti y una que cuesta usarlo.
12. Subiste por error tu `.env` a un repositorio y lo borraste en el siguiente commit. ¿Está la clave a
    salvo? ¿Qué es lo primero que debes hacer?
13. Un agente de código ha cambiado 40 ficheros para una tarea pequeña. ¿Qué harías antes de hacer el
    commit?
14. En la práctica, ¿por qué hay que añadir `.env` al `.gitignore` **antes** del primer `git add .`?

**Reto final.** Añade a tu repositorio de la práctica una prueba que falle a propósito, súbela en una
rama y abre una *pull request*. Después corrige la prueba en la misma rama, sube el cambio y comprueba
que la *pull request* se actualiza. Si tu plataforma ejecuta las pruebas automáticamente, investiga cómo
activarlo para tu repositorio, sin preocuparte de entenderlo todo: lo verás a fondo en la Parte VII, Módulo 1.

## Resumen

- La terminal y las rutas son la base para usar todas las demás herramientas.
- Git guarda el historial en commits, separa el trabajo en ramas y sincroniza con remotos.
- Las *pull requests* añaden revisión antes de fusionar, en cualquier plataforma.
- El depurador, las pruebas y los scripts hacen visibles y repetibles los resultados; los *notebooks*
  sirven para explorar.
- Las claves van en variables de entorno, nunca en el código ni en el historial.

## Siguiente lección

[Módulo 4. Docker y entornos reproducibles](../04-docker-y-entornos-reproducibles/README.md)

## Soluciones

**1.** En `C:\cursos\curso-ia-avanzada\curso`: `..` sube a la carpeta superior y desde ahí entra en
`curso`. Es una ruta relativa, porque parte de donde estás. Lección 01.

**2.** El área de preparación. Eliges los ficheros con `git add`, nombrando solo los dos que quieres, y
después haces el commit. El tercero sigue cambiado, pero fuera del commit. Lecciones 02 y 03.

**3.** Por ejemplo: "Corrige el nivel del trasgu: la ficha dice 6". Antes de guardarlo, `git diff`
muestra las líneas cambiadas; si ya las preparaste con `git add`, `git diff --staged`. Lección 03.

**4.** Las dos ramas cambiaron las mismas líneas de `notas.md`, y Git no sabe con cuál quedarse. Se
resuelve editando el fichero para dejarlo como debe quedar, sin las marcas `<<<<<<<`, `=======` y
`>>>>>>>`; marcándolo como resuelto con `git add`; y terminando con `git commit`. Lección 04.

**5.** `git pull`, para traer esos commits y fusionarlos con los tuyos, resolviendo los conflictos si los
hay. Después, `git push` otra vez. Lección 05.

**6.** Codeberg solo aloja proyectos de software libre y no ofrece alojamiento privado. GitHub tiene
repositorios privados en su plan gratuito, y GitLab, además, se puede instalar en un servidor de la
propia empresa. Lección 06.

**7.** El depurador. Pondría un punto de ruptura donde sospecho que algo va mal e inspeccionaría las
variables, avanzando paso a paso, hasta ver dónde un valor deja de ser el esperado. Lección 07.

**8.** El editor usa otro intérprete de Python, no el del entorno `.venv` del proyecto, y en ese
intérprete no está instalado `yaml`. Se arregla abriendo la carpeta del proyecto y eligiendo el
intérprete de `.venv` con "Python: Select Interpreter". Lección 08.

**9.** Estado oculto: alguna celda usa una variable que se creó en otra celda borrada o que se ejecutó
fuera de orden. Lo habrías detectado reiniciando el núcleo y ejecutando todas las celdas en orden antes
de compartirlo. Lección 09.

**10.** El 429 es de la familia 4xx, errores de la petición: significa demasiadas peticiones. Es la
excepción a la regla: conviene esperar y reintentar. El 401, sin autorización, no se arregla
reintentando: la clave falta o no es válida. Lección 10.

**11.** Cualquiera tres de estas: pone la clave en la cabecera correcta, reintenta los errores
pasajeros, aplica tiempos de espera, convierte el JSON en objetos con atributos, convierte los errores en
excepciones y resuelve el *streaming*. Cuesta una dependencia más, que cambia de versión y puede romper
tu código, y que oculta la petición HTTP. Lección 11.

**12.** No: la clave sigue en el historial, en el primer commit, y cualquiera con una copia del
repositorio la encuentra con `git log -p`. Lo primero es revocarla en la consola del proveedor y crear
una nueva. Lección 12.

**13.** No hacerlo así. Leería el diff para ver qué cambios son de la tarea y cuáles son de más,
descartaría lo que no pedí, ejecutaría las pruebas y, si sigue siendo grande, lo dividiría en varios
commits o volvería a pedirlo en pasos más pequeños. Lección 13.

**14.** Porque `git add .` añade todos los ficheros que Git no ignora. Si `.env` todavía no está en el
`.gitignore`, entra en el commit, y añadirlo después no lo saca del historial. Lección 14.

**Reto final.** No hay una única solución. La *pull request* debe mostrar primero la prueba fallando y,
tras el segundo `push`, el commit nuevo y la prueba pasando. Si activas las pruebas automáticas, el
resultado aparecerá en la propia *pull request*.
