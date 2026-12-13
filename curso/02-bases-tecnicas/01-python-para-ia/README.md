# Módulo 1. Python para IA

[Parte II. Bases técnicas](../README.md)

## Qué vas a conseguir

Al terminar este módulo, escribes programas en Python que procesan ficheros y llaman a APIs de LLM.

## Temas

En este módulo verás Python desde cero hasta nivel operativo: tipos, estructuras, control de flujo, funciones, clases, módulos, ficheros, errores, entornos virtuales y dependencias, consumo de APIs de LLM, pruebas automáticas, introducción a NumPy y pandas, y aprendizaje de Python con asistentes de IA. Incluye una prueba de nivel con itinerario rápido para quien ya programa.

La primera llamada a un LLM llega pronto, en la lección 04, antes de las listas y las funciones: usa el código común del curso sin necesidad de entenderlo por dentro. Las lecciones 14 a 18 explican después cómo funciona una API de LLM, cómo se usan las herramientas y cómo se prueba un programa que llama a un modelo. Los entornos y las API van en pares de lecciones, como en la Parte I: una de concepto, que no depende de ningún producto, y otra de herramienta, con los productos de hoy.

La terminal, el editor y las claves se presentan aquí con lo imprescindible para empezar. El [Módulo 3](../03-entorno-de-desarrollo/README.md) los explica a fondo.

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [Programa](../../glosario.md#p), [intérprete](../../glosario.md#i) y [biblioteca](../../glosario.md#b)
- [Variable](../../glosario.md#v), [función](../../glosario.md#f) y [clase](../../glosario.md#c)
- [Excepción](../../glosario.md#e)
- [Entorno virtual](../../glosario.md#e), [dependencia](../../glosario.md#d) y [fichero de bloqueo](../../glosario.md#f)
- [API](../../glosario.md#a), [SDK](../../glosario.md#s) y [*prompt* de sistema](../../glosario.md#p)
- [JSON](../../glosario.md#j) y [esquema JSON](../../glosario.md#e)
- [Prueba automática](../../glosario.md#p)

## Práctica

Al completar la práctica del módulo, has programado un bucle agéntico mínimo propio: llamar al LLM, ejecutar una herramienta y repetir. Tu agente responde preguntas sobre el canon de *El Bestiario* leyendo las fichas de criatura con herramientas, con un límite de pasos y con pruebas que funcionan sin clave. La práctica está en la lección 22, porque usa los ficheros, las API, las herramientas y las pruebas.

## Si ya programas

Haz la [prueba de nivel](00-prueba-de-nivel.md) del módulo: doce ejercicios cortos, con soluciones y un criterio para decidir. Si la superas, sigue este itinerario rápido, centrado en usar LLM desde Python:

1. [Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md)
2. [Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md)
3. [Gestionar dependencias con uv](12-gestionar-dependencias-con-uv.md)
4. [Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md)
5. [Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md)
6. [Una conversación desde Python](16-una-conversacion-desde-python.md)
7. [Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md)
8. [Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md)
9. [NumPy: cálculos con arrays](19-numpy-calculos-con-arrays.md)
10. [pandas: tablas de datos](20-pandas-tablas-de-datos.md)
11. [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md)
12. [Repaso: Python para IA](23-repaso.md)

## Lecciones

0. [Prueba de nivel](00-prueba-de-nivel.md) (práctica)

### Primeros pasos

1. [Qué es programar y por qué Python](01-que-es-programar-y-por-que-python.md)
2. [Instalar Python y ejecutar tu primer programa](02-instalar-python-y-ejecutar-tu-primer-programa.md)
3. [Valores, tipos y variables](03-valores-tipos-y-variables.md)
4. [Tu primera llamada a un LLM](04-tu-primera-llamada-a-un-llm.md) (práctica)

### Python esencial

5. [Listas y diccionarios](05-listas-y-diccionarios.md)
6. [Condiciones y bucles](06-condiciones-y-bucles.md)
7. [Funciones](07-funciones.md)
8. [Leer y escribir ficheros](08-leer-y-escribir-ficheros.md)
9. [Errores y excepciones](09-errores-y-excepciones.md)
10. [Módulos y paquetes](10-modulos-y-paquetes.md)
11. [Entornos virtuales y dependencias](11-entornos-virtuales-y-dependencias.md)
12. [Gestionar dependencias con uv](12-gestionar-dependencias-con-uv.md)
13. [Clases y objetos](13-clases-y-objetos.md)

### Python con LLM

14. [Cómo funciona una API de LLM](14-como-funciona-una-api-de-llm.md)
15. [Las API de LLM de hoy](15-las-api-de-llm-de-hoy.md)
16. [Una conversación desde Python](16-una-conversacion-desde-python.md)
17. [Herramientas: el modelo pide, tu código ejecuta](17-herramientas-el-modelo-pide-tu-codigo-ejecuta.md)
18. [Comprobar tu código con pruebas](18-comprobar-tu-codigo-con-pruebas.md)

### Datos y aprendizaje

19. [NumPy: cálculos con arrays](19-numpy-calculos-con-arrays.md)
20. [pandas: tablas de datos](20-pandas-tablas-de-datos.md)
21. [Aprender Python con un asistente de IA](21-aprender-python-con-un-asistente-de-ia.md)

### Cierre

22. [Programa tu bucle agéntico](22-programa-tu-bucle-agentico.md) (práctica)
23. [Repaso: Python para IA](23-repaso.md)

## Código

El código de las lecciones está en [`codigo/02-bases-tecnicas/01-python-para-ia/`](../../../codigo/02-bases-tecnicas/01-python-para-ia/): una carpeta por lección con programa, cada una con su programa y sus pruebas. La práctica está en [`22-programa-tu-bucle-agentico/`](../../../codigo/02-bases-tecnicas/01-python-para-ia/22-programa-tu-bucle-agentico/).

Todos los programas que llaman a un LLM usan la capa de proveedores del curso, [`codigo/comun/llm.py`](../../../codigo/comun/llm.py), que se presenta en la lección 04 y se recorre en la lección 15. Cómo preparar el entorno, ejecutar los programas y lanzar las pruebas está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Siguiente: [Módulo 2. Matemáticas para IA](../02-matematicas-para-ia/README.md)
