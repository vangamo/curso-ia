---
id: 02-03-07
titulo: "El editor y la depuración"
parte: 02
modulo: 03
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-03-01, 02-01-09]
volatilidad: estable
revisado: 2026-12
---

# El editor y la depuración

## Qué vas a aprender

- Qué aporta un editor de código frente a un editor de texto.
- Qué es depurar y cómo funcionan los puntos de ruptura, la ejecución paso a paso y la inspección de
  variables.
- Por qué el depurador encuentra antes los errores que llenar el código de `print`.

## La idea clave

Un **editor de código** entiende el lenguaje: colorea, completa, avisa de errores mientras escribes y
te lleva a la definición de cada nombre. Su herramienta más potente es el **depurador**: detiene el
programa en la línea que eliges, un **[punto de ruptura](../../glosario.md#p)**, y te deja ver el valor de cada variable y
avanzar línea a línea. En lugar de adivinar qué pasa dentro del programa, lo miras.

## Explicación

### Qué aporta un editor de código

Desde el Módulo 1 escribes programas con un editor. Estas son las funciones que más tiempo ahorran:

- **Coloreado de sintaxis.** Las palabras del lenguaje, los textos y los comentarios en colores
  distintos. Unas comillas sin cerrar se ven al instante.
- **Avisos mientras escribes.** Un nombre mal escrito o una variable que no existe aparecen subrayados
  antes de ejecutar nada. Las anotaciones de tipos de los programas del curso, como `-> float`, hacen
  que estos avisos sean más precisos.
- **Autocompletado.** Escribes `card.` y el editor te ofrece lo que tiene ese objeto.
- **Navegación.** Ir a la definición de una función, ver dónde se usa o cambiarle el nombre en todo el
  proyecto de una vez.
- **Terminal, Git y pruebas integrados.** La terminal en un panel, los ficheros cambiados marcados y las
  pruebas con un botón para ejecutarlas.

Todo eso funciona gracias a un **servidor de lenguaje**, un programa que analiza tu código mientras
escribes. Por eso el editor necesita saber qué Python usa tu proyecto: el de `codigo/.venv`. Si elige
otro, marcará como errores las bibliotecas que sí están instaladas. Lo configurarás en la próxima
lección.

### Depurar: ver el programa por dentro

**Depurar** es encontrar y corregir errores. Cuando un programa falla con una excepción, la traza te
dice dónde, como viste en la lección
[Errores y excepciones](../01-python-para-ia/09-errores-y-excepciones.md). Los errores difíciles son
los otros: el programa termina sin quejarse, pero el resultado está mal.

El **[depurador](../../glosario.md#d)** ejecuta el programa bajo control. Sus herramientas son cuatro:

1. **Punto de ruptura.** Una marca en una línea: el programa se detiene justo antes de ejecutarla. En
   los editores se pone haciendo clic a la izquierda del número de línea, y aparece un punto rojo.
2. **Inspección de variables.** Con el programa detenido, ves el valor de todas las variables en ese
   instante. Puedes también escribir expresiones, como `card["region"]`, y ver su valor.
3. **Ejecución paso a paso.** Avanzas de una en una: **paso a paso por encima** ejecuta la línea entera,
   aunque llame a una función; **paso a paso por dentro** entra en la función a la que llama; y
   **continuar** sigue hasta el próximo punto de ruptura.
4. **Pila de llamadas.** Qué función llamó a cuál hasta llegar a la línea actual.

### ¿Y por qué no `print`?

Añadir `print` para ver valores funciona, y a veces basta. Pero tiene costes: hay que adivinar de
antemano qué imprimir, ejecutar, mirar, añadir otro `print` y volver a ejecutar. Los `print` se quedan
olvidados en el código. Y en un bucle de mil vueltas, la salida es ilegible.

Con el depurador, te detienes una vez y ves **todo**: todas las variables, en cualquier vuelta,
cambiando a medida que avanzas. Si el valor que buscas no es el que esperabas, preguntas otra cosa sin
volver a ejecutar.

### Un error para cazar

El programa
[`region_levels.py`](../../../codigo/02-bases-tecnicas/03-entorno-de-desarrollo/07-el-editor-y-la-depuracion/region_levels.py)
calcula el nivel de desafío medio de una región. Tiene un error a propósito:

```text
Nivel medio de branas: 1.4
```

Las Brañas tienen tres criaturas: el cuélebre, con nivel 13; el ojáncanu, con 12; y el trasgu, con 6. La
media debería ser 10,3. No hay ninguna excepción: el programa simplemente se equivoca.

Con un punto de ruptura dentro del bucle de `mean_level` y el programa detenido, inspeccionas `total` y
`count` vuelta a vuelta. En la primera, con el anzu, que no es de las Brañas, `total` sigue a 0, como
debe; pero `count` va a subir. En la segunda, `count` ya vale 1, y la criatura tampoco era de las
Brañas. Ahí está el error: `count` cuenta todas las criaturas, no solo las de la región. Al final,
divide 31 entre 22.

Encontrarlo así lleva un minuto. Mirando el código, es fácil no ver que una línea tiene un nivel de
sangría distinto del que debería.

### El depurador de Python, sin editor

Python trae su propio depurador para la terminal, `pdb`. Si escribes `breakpoint()` en una línea del
programa y lo ejecutas, se detiene ahí y te deja escribir órdenes: `p` y una expresión muestra su valor;
`n` ejecuta la siguiente línea; `s` entra en una función; `c` continúa; `q` sale. También puedes
lanzarlo sin tocar el código, con `python -m pdb`, y poner el punto de ruptura desde dentro:

```text
(Pdb) b 25
Breakpoint 1 at ...region_levels.py:25
(Pdb) c
> ...region_levels.py(25)mean_level()
-> count += 1
(Pdb) p card["id"], total, count
('anzu', 0, 0)
(Pdb) c
> ...region_levels.py(25)mean_level()
-> count += 1
(Pdb) p card["id"], total, count
('basilisco', 0, 1)
```

Es menos cómodo que el depurador de un editor, pero funciona en cualquier sitio, también en un servidor
remoto sin interfaz gráfica.

## Ejemplos

### En el proyecto conductor

Cuando el agente de la práctica
[Programa tu bucle agéntico](../01-python-para-ia/22-programa-tu-bucle-agentico.md) da una respuesta
extraña, un punto de ruptura en el bucle de `run_agent` te deja ver, en cada vuelta, la lista
`messages` completa: qué herramienta pidió el modelo, con qué argumentos y qué le devolvió tu código.
Es la forma más directa de saber si el fallo está en el modelo o en tus herramientas.

### En el mundo real

Una tienda en línea cobra mal los gastos de envío a algunas islas, pero solo a veces. Una persona del
equipo pone un punto de ruptura en la función que los calcula, con una **condición**: que solo se
detenga cuando el código postal empiece por 35 o por 38. Al detenerse, ve que el código postal llega
como número y ha perdido algún cero por el camino. Los depuradores de los editores permiten estas
condiciones con el botón derecho sobre el punto de ruptura.

### Contraejemplo o caso límite

El depurador detiene el programa, y algunos programas no se pueden detener. Si depuras una llamada a la
API de un LLM y te quedas cinco minutos mirando variables, la conexión puede caducar y el programa
fallar por un motivo que no tiene nada que ver con tu error. En esos casos, inspecciona antes y después
de la llamada, o registra la información en un fichero y revísala después.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa el depurador cuando un programa da un resultado equivocado sin errores, o cuando no entiendes qué
  hace un código que no has escrito tú, como el de un asistente de IA.
- Pon el punto de ruptura justo antes de donde sospechas que algo va mal, y avanza paso a paso.

**Cuándo no:**

- Para comprobar un valor una sola vez, un `print` es más rápido. Bórralo después.
- No uses el depurador para comprobar que el código funciona de forma permanente: eso lo hacen las
  pruebas automáticas.

## Resumen

- Un editor de código colorea, avisa de errores, completa y navega, gracias a un servidor de lenguaje
  que necesita conocer el Python del proyecto.
- El depurador detiene el programa en un punto de ruptura para inspeccionar las variables.
- Se avanza paso a paso por encima, por dentro de las funciones o hasta el siguiente punto de ruptura.
- El depurador encuentra antes los errores sin excepción que los `print`.
- `breakpoint()` y `python -m pdb` depuran desde la terminal, sin editor.

## Siguiente lección

[VS Code y sus alternativas hoy](08-vs-code-y-sus-alternativas-hoy.md)
