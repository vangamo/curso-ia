---
id: 02-01-04
titulo: "Tu primera llamada a un LLM"
parte: 02
modulo: 01
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-01-02, 02-01-03]
volatilidad: volatil
revisado: 2026-12
---

# Tu primera llamada a un LLM

## Qué vas a aprender

- Qué es una clave de API y cómo conseguir una gratis.
- Dónde guardarla para que tus programas la usen sin escribirla en el código.
- Cómo hacer una pregunta a un LLM desde Python con una sola línea.

## La idea clave

Un programa de Python puede hablar con un LLM igual que tú hablas con un *chatbot*: le envía un texto
y recibe otro. Para hacerlo necesita una **clave de API**, que identifica tu cuenta ante el proveedor,
y el código común del curso, que se encarga del resto.

## Explicación

### Del *chatbot* a la API

En la Parte I usabas un LLM a través de la web o la aplicación de un *chatbot*. Esos productos son,
por debajo, programas que envían tu mensaje a un modelo y te muestran la respuesta. Los proveedores
ofrecen esa misma puerta a cualquier programa: una **[API](../../glosario.md#a)** (*application
programming interface*, "interfaz de programación de aplicaciones"), que es un conjunto de órdenes que
un programa puede enviar a otro a través de internet.

Con la API, el modelo deja de estar en una ventana y pasa a ser una pieza de tus programas. Puedes
preguntarle por cada una de las 22 criaturas del canon sin copiar y pegar, o hacer que responda
preguntas consultando las fichas, que es la práctica de este módulo.

Cómo funciona una petición por dentro lo verás en la lección
[Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md). Aquí solo la usas.

### La clave: tu llave de acceso

El proveedor tiene que saber quién hace cada petición, para aplicarle los límites de su plan y, si es
de pago, cobrarle. Por eso cada petición lleva una **clave de API**: un texto largo y secreto, como
`AIzaSyD...`, que funciona como una contraseña.

Quien tiene tu clave puede usar tu cuenta. Por eso nunca se escribe dentro de un programa, que acabará
compartido o publicado, sino en un fichero aparte que se queda en tu equipo.

> **Primer contacto: la clave en `.env`.** Los programas del curso leen las claves de un fichero
> llamado `.env`, dentro de la carpeta `codigo/`. Basta con tres reglas: no lo compartas, no lo copies
> en ningún documento ni chat, y si crees que alguien ha visto tu clave, bórrala en la web del
> proveedor y crea otra. El proyecto ya está preparado para que `.env` no se suba nunca a un
> repositorio. La lección [Secretos y variables de entorno](../03-entorno-de-desarrollo/12-secretos-y-variables-de-entorno.md)
> lo explica a fondo.

### El código común: `ask()`

Cada proveedor de LLM tiene su propia forma de recibir las peticiones. Para que no tengas que
aprenderlas todas antes de empezar, el curso incluye una **capa de proveedores** en
[`codigo/comun/llm.py`](../../../codigo/comun/llm.py). Su función más sencilla es `ask()`: le das una
pregunta y te devuelve la respuesta como texto.

```python
from comun.llm import ask

answer = ask("¿Dónde vive el cuélebre?")
```

La primera línea trae la función `ask` desde el código común; la segunda la usa y guarda la respuesta
en una variable, como cualquier otro valor. El mismo programa funciona con varios proveedores: el que
uses se elige en el fichero `.env`, no en el código. En la lección
[Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md) leerás por dentro la capa y compararás los
proveedores.

## Ejemplos

### En el proyecto conductor

El programa de esta práctica pregunta por el cuélebre, el dragón del folclore asturiano, que tiene
[ficha en el canon](../../../proyectos/el-bestiario/criaturas/cuelebre.md). Ejecutado con el
proveedor predeterminado, respondió esto:

```text
Pregunta: Describe en dos frases al cuélebre, el dragón del folclore asturiano.
Respuesta: El cuélebre es una gigantesca serpiente alada de escamas casi impenetrables que habita en
las cuevas y bosques asturianos custodiando fabulosos tesoros y ninfas llamadas xanas. [...]
```

Tu respuesta será distinta: un LLM no responde dos veces igual. Compárala con la ficha y fíjate en si
añade detalles que la ficha no tiene. Ya sabes, por la lección
[Alucinaciones](../../01-usar-la-ia/01-que-es-la-ia-hoy/07-alucinaciones.md), que un detalle
convincente no tiene por qué ser cierto: puede ser una **[alucinación](../../glosario.md#a)**.

### En el mundo real

Un departamento de atención al cliente tiene una hoja con cientos de preguntas frecuentes sin
responder. Un programa de pocas líneas recorre la hoja, llama a la API con cada pregunta y guarda un
borrador de respuesta que después revisa una persona. Lo que en el *chatbot* serían cientos de copias y
pegados, con la API es un programa que se ejecuta una vez.

### Contraejemplo o caso límite

Ejecutas el programa sin haber guardado la clave y aparece un error largo que termina así:

```text
comun.llm.MissingKeyError: Falta la clave de gemini: define la variable GEMINI_API_KEY en
codigo/.env o en el entorno. Cómo obtenerla: curso/02-bases-tecnicas/01-python-para-ia/15-las-api-de-llm-de-hoy.md
```

El código común detecta que falta la clave y te dice qué variable definir. Revisa que el fichero se
llama exactamente `.env` (no `.env.txt` ni `env`), que está dentro de `codigo/` y que no hay espacios
alrededor del signo `=`.

## Pruébalo

Tardarás unos 15 minutos. La práctica funciona con el plan gratuito de Google AI Studio, que es el
proveedor predeterminado del curso.

**1. Crea tu clave.** Entra en [Google AI Studio](https://aistudio.google.com/) con una cuenta de
Google, abre la sección de claves de API ("Get API key") y crea una clave. Cópiala.

Antes de usarla, ten en cuenta que en el plan gratuito Google puede usar lo que envías para mejorar
sus productos. No envíes datos personales ni confidenciales; es lo que viste en
[Qué no compartir con un asistente](../../01-usar-la-ia/06-uso-responsable/01-que-no-compartir-con-un-asistente.md).
Las preguntas sobre *El Bestiario* no tienen ese problema.

**2. Guárdala en `.env`.** En la terminal, dentro de `codigo/`, copia la plantilla `.env.example` como
`.env`. En Windows (PowerShell):

```powershell
Copy-Item .env.example .env
```

En macOS y Linux:

```bash
cp .env.example .env
```

Abre `.env` con tu editor, pega la clave detrás de `GEMINI_API_KEY=` y guarda:

```text
GEMINI_API_KEY=AIzaSy...tu-clave-entera
```

Deja vacías las demás líneas. Con `LLM_PROVIDER` vacío, el código usa el proveedor predeterminado.

**3. Ejecuta el programa.** Desde `codigo/`:

```bash
uv run python 02-bases-tecnicas/01-python-para-ia/04-tu-primera-llamada-a-un-llm/first_call.py
```

En unos segundos verás la pregunta y la respuesta. Si tarda más o aparece un error con el código
`503`, el servicio está saturado: espera un minuto y vuelve a intentarlo.

**4. Haz tu pregunta.** Abre
[`first_call.py`](../../../codigo/02-bases-tecnicas/01-python-para-ia/04-tu-primera-llamada-a-un-llm/first_call.py)
en el editor, cambia el texto de `question` por otra pregunta sobre una criatura del canon y vuelve a
ejecutarlo. El programa completo cabe en unas líneas:

```python
from comun.llm import ask

# La pregunta es un texto normal: cámbiala por la que quieras
question = "Describe en dos frases al cuélebre, el dragón del folclore asturiano."

# ask() envía la pregunta al proveedor que elijas en .env y devuelve el texto de la respuesta
answer = ask(question)

print(f"Pregunta: {question}")
print(f"Respuesta: {answer}")
```

Todo lo que hay en él ya lo conoces, salvo la primera línea, que trae `ask` del código común. La
lección [Módulos y paquetes](10-modulos-y-paquetes.md) explica cómo funciona.

**Sin cuenta de Google.** Si no quieres usar Google, tienes dos alternativas:

- **Otro proveedor.** La lección [Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md) compara los
  proveedores que admite el código común y cómo elegir uno en `.env`. Ten en cuenta que no todos
  tienen plan gratuito de API.
- **Un modelo en tu equipo, gratis y sin cuenta.** Con Ollama, un programa que ejecuta modelos
  abiertos en local, escribe `LLM_PROVIDER=ollama` en `.env`. Necesitas instalarlo y descargar un
  modelo; lo montarás paso a paso en la práctica
  [Tu entorno del curso con un LLM local](../04-docker-y-entornos-reproducibles/11-tu-entorno-del-curso-con-un-llm-local.md).
  Los modelos pequeños responden peor y más despacio que los de un proveedor en la nube.

> **En tu empresa, esto es...**
> Conectar un programa interno a un LLM con la clave de la empresa: el primer paso de cualquier
> automatización con IA, como redactar borradores de respuesta para el servicio de atención al
> cliente o resumir los informes del día.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa la API cuando quieres que un programa haga muchas preguntas, o la misma pregunta con datos
  distintos.
- Usa el plan gratuito para aprender y para prototipos con datos que no sean sensibles.

**Cuándo no:**

- Para una pregunta suelta, el *chatbot* es más cómodo que un programa.
- No envíes datos personales ni confidenciales con un plan gratuito que los usa para mejorar el
  producto: con datos de trabajo, usa el plan de pago de tu empresa o un modelo local.

## Resumen

- Una API permite que un programa use un LLM como pieza propia, sin pasar por la ventana del
  *chatbot*.
- La clave de API identifica tu cuenta y es secreta: va en `codigo/.env`, nunca en el código.
- `ask()`, del código común del curso, envía una pregunta y devuelve la respuesta como texto.
- El proveedor se elige en `.env`; sin elegir ninguno, el curso usa uno con plan gratuito.

## Siguiente lección

[Listas y diccionarios](05-listas-y-diccionarios.md)
