---
id: 01-05-02
titulo: 'Disparadores, pasos y acciones'
parte: 01
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-05-01]
volatilidad: estable
revisado: 2026-12
---

# Disparadores, pasos y acciones

## Qué vas a aprender

- Cuáles son las tres piezas de cualquier flujo: el disparador, los pasos y las acciones.
- Cómo pasan los datos de un paso al siguiente.
- Cómo hace un flujo cosas distintas según el caso, con condiciones y rutas.

## La idea clave

Todo flujo tiene la misma forma: un **disparador** que lo pone en marcha, unos **pasos** que
transforman los datos y unas **acciones** que dejan algo hecho fuera del flujo. Cada paso recibe los
datos de los anteriores, y las condiciones deciden por qué ruta sigue cada caso.

## Explicación

En la lección anterior escribiste tareas con la frase "Cuando pase X, quiero que se haga Y". Esa frase
ya contiene el flujo: "cuando pase X" es el disparador y "que se haga Y" son los pasos y las acciones.
Un **flujo** es la descripción de esa tarea en piezas que una plataforma puede
ejecutar. Todas las plataformas que verás en este módulo usan las mismas piezas, aunque les den nombres
distintos.

### El disparador

El **[disparador](../../glosario.md#d)** (*trigger*) es el suceso que pone en marcha el flujo. Hay dos
familias:

- **Por suceso:** llega un correo, alguien rellena un formulario, aparece una fila nueva en una hoja de
  cálculo, se sube un fichero a una carpeta.
- **Por hora:** cada día a las ocho, cada lunes, el primer día del mes.

Algunos disparadores se enteran al momento; otros consultan cada cierto tiempo si ha pasado algo, por
ejemplo cada 15 minutos. Para la mayoría de tareas personales, unos minutos de retraso no importan.

Un flujo tiene un solo disparador. Si quieres que dos sucesos distintos pongan en marcha lo mismo,
normalmente necesitas dos flujos.

### Los pasos

Cada vez que el disparador salta, la plataforma ejecuta los pasos en orden. Un paso recibe datos, hace
algo con ellos y deja un resultado para los siguientes. Hay pasos que solo transforman:

- dar formato a una fecha o a un importe;
- quedarse con una parte de un texto;
- pedir a un modelo de lenguaje que clasifique, extraiga o resuma, como verás en la lección
  [Un paso con LLM](05-un-paso-con-llm.md).

### Las acciones

Una **[acción](../../glosario.md#a)** es un paso que deja algo hecho fuera de la plataforma: añade una
fila a una hoja de cálculo, envía un correo, crea una tarea en tu gestor de proyectos, guarda un
fichero. Las acciones son las que importan, porque son las que se notan. También son las que pueden
hacer daño si se equivocan: un correo enviado no se puede recuperar.

### Los datos que viajan

El disparador no solo avisa de que ha pasado algo: trae sus datos. Un formulario trae cada respuesta;
un correo trae el remitente, el asunto, el texto y los adjuntos. Cada paso puede usar los datos del
disparador y los de cualquier paso anterior. En el editor de una plataforma, eso se ve como una lista
de campos que puedes insertar donde los necesites: "en el asunto del correo, pon el campo *nombre* del
formulario".

### Condiciones y rutas

No todos los casos deben seguir el mismo camino. Una **condición** deja pasar solo los casos que
cumplen algo ("solo si el importe es mayor de 1.000 euros"). Una **ruta** divide el flujo en ramas: un
caso va por una y otro por otra, según una condición.

Este es el esquema general:

```mermaid
flowchart LR
    D["Disparador<br/>(un suceso o una hora)"] --> P1["Paso<br/>transforma los datos"]
    P1 --> P2["Paso<br/>decide o clasifica"]
    P2 --> C{"¿Condición?"}
    C -->|Sí| A1["Acción<br/>deja algo hecho"]
    C -->|No| A2["Otra acción"]
```

## Ejemplos

### En el proyecto conductor

El flujo de propuestas de criatura, dibujado con las tres piezas:

```mermaid
flowchart LR
    D["Disparador<br/>fila nueva en las respuestas<br/>del formulario"] --> L["Paso con LLM<br/>compara la propuesta<br/>con las reglas del canon"]
    L --> A["Acción<br/>añade la propuesta y la decisión<br/>a la hoja de revisión"]
```

- **Disparador:** alguien rellena el formulario "Propón una criatura" y su respuesta aparece como fila
  nueva en una hoja de cálculo. Trae el nombre, la tradición, la fuente y una descripción breve.
- **Paso:** un modelo de lenguaje recibe esos datos y las reglas del canon, y devuelve la región, la
  decisión y el motivo.
- **Acción:** se añade una fila a una hoja de revisión con la propuesta, la decisión y el estado
  "pendiente", para que el autor la apruebe.

En las lecciones siguientes este flujo ganará una ruta para los errores y una revisión antes de dar
nada por bueno.

### En el mundo real

Una academia de idiomas quiere atender las solicitudes de información de su web:

- **Disparador:** un formulario nuevo en la web.
- **Pasos:** un modelo detecta el idioma que interesa y el nivel que dice tener la persona.
- **Ruta:** si pide un curso que existe, va a una rama; si no, a otra.
- **Acciones:** en la primera rama, se crea un contacto en su gestor de clientes y se prepara un
  borrador de respuesta con el folleto del curso; en la segunda, se avisa a la coordinadora.

### Contraejemplo o caso límite

Alguien intenta montar un flujo "cuando llegue un correo importante". El disparador no existe: las
plataformas saben reconocer "un correo nuevo" o "un correo de esta dirección", pero no "importante".
La solución es separar: el disparador es "un correo nuevo", y un paso con LLM decide si es importante.
Lo que la plataforma no sabe reconocer no puede ser el disparador; tiene que ser un paso.

## Pruébalo

Elige la tarea que señalaste en la lección anterior y dibújala en papel con las tres piezas. Para cada
una, escribe qué datos trae o produce. Marca con un círculo el paso que necesita leer y decidir, y con
una estrella la acción que más daño haría si se equivocara. Calcula unos 10 minutos. Guarda el dibujo:
lo usarás en la práctica.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa rutas cuando distintos casos necesitan acciones distintas.
- Usa condiciones para que el flujo no haga nada con los casos que no le interesan.

**Cuándo no:**

- No intentes poner en el disparador lo que exige leer y decidir: va en un paso.
- No metas muchas rutas en tu primer flujo. Empieza con una sola y añade las demás cuando funcione.

## Resumen

- Un flujo tiene un disparador, unos pasos y unas acciones.
- El disparador es un suceso o una hora, y trae sus datos.
- Cada paso usa los datos del disparador y de los pasos anteriores.
- Las acciones dejan algo hecho fuera del flujo y son las que hay que vigilar.
- Las condiciones y las rutas permiten tratar cada caso de forma distinta.

## Siguiente lección

[Plataformas de flujos](03-plataformas-de-flujos.md)
