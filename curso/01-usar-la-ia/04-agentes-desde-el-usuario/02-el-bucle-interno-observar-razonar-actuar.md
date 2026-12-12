---
id: 01-04-02
titulo: 'El bucle interno: observar, razonar, actuar'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-01]
volatilidad: estable
revisado: 2026-12
---

# El bucle interno: observar, razonar, actuar

## Qué vas a aprender

- Qué ocurre en cada paso de un agente: observar, razonar y actuar con una herramienta.
- Cómo se ve ese ciclo desde fuera, en la lista de acciones que muestran los productos.
- Por qué cada vuelta del ciclo depende de lo que encontró la anterior.

## La idea clave

El **[bucle interno](../../glosario.md#b)** es el ciclo que un agente repite en cada paso: mira lo que
tiene, decide qué hacer, lo hace con una herramienta y mira el resultado. Cada vuelta es una acción
concreta, como buscar, abrir una página o leer un archivo. Es la parte del agente que puedes ver
mientras trabaja.

## Explicación

### Tres verbos que se repiten

Un agente no planea todos sus pasos de antemano y luego los ejecuta a ciegas. Da un paso, mira qué ha
pasado y decide el siguiente. Cada vuelta tiene tres momentos:

```mermaid
flowchart LR
    O[Observar<br/>lo que tiene] --> R[Razonar<br/>qué hacer ahora]
    R --> A[Actuar<br/>con una herramienta]
    A --> O
```

1. **Observar.** El agente mira todo lo que tiene en su contexto: tu encargo, lo que ha hecho hasta
   ahora y el resultado de la última acción. Por ejemplo, la lista de resultados de una búsqueda.
2. **Razonar.** El modelo decide qué hacer a continuación: abrir el tercer resultado, porque parece
   una fuente oficial; buscar otra cosa, porque nada encaja; o dar la tarea por terminada.
3. **Actuar.** El agente usa una herramienta: busca, abre la página, hace clic, escribe en un
   formulario o ejecuta un programa. La herramienta devuelve un resultado, y el ciclo empieza otra vez.

El modelo es el mismo que en un chat: predice texto. La diferencia es que parte de ese texto es una
orden para una herramienta, como "buscar: criaturas del folclore finlandés", y el producto la ejecuta y
le devuelve el resultado. Ya lo viste con la búsqueda web del Módulo 2: el agente hace eso mismo muchas
veces seguidas.

### Por qué es un bucle y no una lista

Cada vuelta depende de la anterior. Si la búsqueda no encuentra nada útil, el agente reformula la
búsqueda. Si la página pide aceptar las cookies, primero hace clic en "Aceptar". Si el archivo está en
otro formato del esperado, cambia de herramienta. Nadie le ha dicho esos pasos: los decide al observar el
resultado.

Por eso un agente puede resolver tareas que no se pueden describir paso a paso de antemano. Y por eso
también puede desviarse: si observa mal o razona mal en una vuelta, todas las siguientes parten de ese
error. Lo verás en la lección [Cuando el bucle falla](13-cuando-el-bucle-falla.md).

### Cómo se ve desde fuera

Los productos muestran el bucle interno como una lista de acciones que crece mientras el agente trabaja.
Cada línea suele ser una vuelta del bucle:

> Buscando "kappa folclore japonés fuentes"...
> Leyendo es.wikipedia.org/wiki/Kappa...
> Leyendo una recopilación de folclore japonés...
> Buscando "kappa ilustraciones periodo Edo"...
> Escribiendo el borrador...

Algunos productos muestran también el razonamiento, en frases como "La primera fuente no cita textos
antiguos; voy a buscar una recopilación de folclore". Otros solo enseñan las acciones. En los agentes que
manejan un navegador o un ordenador, a veces ves la pantalla en directo: el cursor que se mueve, la página
que se abre.

Aprender a leer esa lista es útil por dos motivos. Primero, te dice si el agente va por buen camino antes
de que termine. Segundo, es la prueba de lo que ha hecho: si el informe final cita una fuente que no
aparece en la lista de acciones, el agente no la ha leído.

### El bucle interno y tus herramientas

Lo que el agente puede hacer en cada vuelta depende de las herramientas que tiene. Un agente sin acceso a
internet no puede buscar; uno sin acceso a tus archivos no puede leerlos. Por eso los productos te piden
permisos: cada permiso es una herramienta más en el bucle. Cuántos dar y cuándo pedir confirmación es el
tema de la lección [Autonomía y control](04-autonomia-y-control.md). Cómo se diseñan y se programan esas
herramientas, y cómo decide el modelo cuál usar, lo verás con código en el
[módulo de agentes de la Parte VI](../../06-construir-aplicaciones/10-agentes/README.md).

## Ejemplos

### En el proyecto conductor

Pides a un agente: "Busca en qué fuentes antiguas aparece el basilisco y resume qué dice cada una".
Su lista de acciones podría ser esta: busca "basilisco fuentes antiguas"; abre un artículo de
divulgación; observa que cita a Plinio el Viejo; busca "Plinio Historia natural basilisco"; abre una
edición de dominio público del libro VIII; lee el pasaje; observa que el artículo citaba también a otro
autor; lo busca; y escribe el resumen. Son ocho o nueve vueltas del bucle interno, y ninguna estaba
escrita en tu encargo: cada una salió de lo que el agente encontró en la anterior. Compara el resumen con
la [ficha del basilisco](../../../proyectos/el-bestiario/criaturas/basilisco.md) del canon.

### En el mundo real

Un administrativo pide a un agente que descargue las facturas del mes del portal de un proveedor. El
agente abre el portal y observa la pantalla de inicio de sesión. Decide pedir las credenciales y
espera. Ya dentro, busca el menú "Facturas", filtra por fechas y descarga la primera. Al ver que cada
descarga abre una pestaña nueva, cambia de táctica y las descarga desde la lista. Cada uno de esos
movimientos es una vuelta del bucle interno.

### Contraejemplo o caso límite

En la lista de acciones de un agente aparece diez veces seguidas "Buscando precio de vuelos
Madrid-Tokio...", siempre con la misma búsqueda. El bucle interno sigue girando, pero no avanza: el
agente observa el mismo resultado, razona lo mismo y repite la misma acción. Más vueltas no significan
más progreso. Reconocer esta señal es el objetivo de este módulo.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Mira la lista de acciones al principio de la tarea: en las primeras vueltas se ve si el agente ha
  entendido el encargo.
- Compárala con el resultado final para saber qué fuentes ha leído de verdad.

**Cuándo no:**

- No hace falta vigilar cada vuelta de una tarea larga: revisa al principio, a mitad y al final.
- No tomes una lista de acciones larga como señal de calidad. Lo que importa es si avanza.

## Resumen

- El bucle interno repite tres momentos: observar, razonar y actuar con una herramienta.
- Cada vuelta depende del resultado de la anterior, y por eso el agente se adapta y también puede
  desviarse.
- Los productos lo muestran como una lista de acciones que crece mientras el agente trabaja.
- Lo que el agente puede hacer en cada vuelta depende de las herramientas y los permisos que le das.

## Siguiente lección

[El bucle externo: planificar, revisar, repetir](03-el-bucle-externo-planificar-revisar-repetir.md)
