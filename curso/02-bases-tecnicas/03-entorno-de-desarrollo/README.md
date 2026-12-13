# Módulo 3. Entorno de desarrollo

[Parte II. Bases técnicas](../README.md)

## Qué vas a conseguir

Al terminar este módulo, trabajas con un flujo profesional de control de versiones y gestionas credenciales sin exponerlas.

## Temas

En este módulo verás la línea de comandos, Git y GitHub (ramas, *pull requests*, colaboración), el editor (por ejemplo, VS Code) y la depuración, notebooks frente a scripts, HTTP, REST y JSON, SDKs, gestión de secretos y variables de entorno, y el desarrollo asistido por IA.

## Términos clave

Estos son algunos de los términos más importantes del módulo. Los tienes todos en el
[glosario](../../glosario.md).

- [Terminal](../../glosario.md#t) y [ruta](../../glosario.md#r)
- [Control de versiones](../../glosario.md#c), [repositorio](../../glosario.md#r) y [*commit*](../../glosario.md#c)
- [*Diff*](../../glosario.md#d), [rama](../../glosario.md#r), [fusión](../../glosario.md#f) y [conflicto](../../glosario.md#c)
- [Repositorio remoto](../../glosario.md#r) y [*pull request*](../../glosario.md#p)
- [Depurador](../../glosario.md#d) y [punto de ruptura](../../glosario.md#p)
- [*Notebook*](../../glosario.md#n)
- [HTTP](../../glosario.md#h) y [código de estado](../../glosario.md#c)
- [Variable de entorno](../../glosario.md#v) y [secreto](../../glosario.md#s)

## Práctica

Al completar la práctica del módulo, has publicado en GitHub, o en una alternativa como GitLab o Codeberg, tu propio repositorio de *El Bestiario*, con tus prácticas de los módulos 1 y 2, sus pruebas y un `.gitignore` que protege tus claves. Le añades una función de búsqueda con ayuda de un asistente de código, en una rama que fusionas mediante una *pull request* revisada, y compruebas que ninguna clave ha llegado al historial. La práctica está en la lección 14, porque usa Git, la plataforma, los secretos y el flujo de trabajo con asistentes.

## Lecciones

### La terminal y Git

1. [La línea de comandos](01-la-linea-de-comandos.md)
2. [Control de versiones con Git](02-control-de-versiones-con-git.md)
3. [Commits e historial](03-commits-e-historial.md)
4. [Ramas y fusiones](04-ramas-y-fusiones.md)
5. [Repositorios remotos y *pull requests*](05-repositorios-remotos-y-pull-requests.md)
6. [GitHub y sus alternativas hoy](06-github-y-sus-alternativas-hoy.md)

### El editor

7. [El editor y la depuración](07-el-editor-y-la-depuracion.md)
8. [VS Code y sus alternativas hoy](08-vs-code-y-sus-alternativas-hoy.md)
9. [Notebooks frente a scripts](09-notebooks-frente-a-scripts.md)

### Hablar con servicios

10. [HTTP, REST y JSON](10-http-rest-y-json.md)
11. [SDKs: lo que hacen por ti](11-sdks-lo-que-hacen-por-ti.md)
12. [Secretos y variables de entorno](12-secretos-y-variables-de-entorno.md)

### Programar con IA

13. [Desarrollo asistido por IA](13-desarrollo-asistido-por-ia.md)
14. [Publica tu Bestiario en GitHub](14-publica-tu-bestiario-en-github.md)
15. [Repaso](15-repaso.md)

## Código

El código de las lecciones está en [`codigo/02-bases-tecnicas/03-entorno-de-desarrollo/`](../../../codigo/02-bases-tecnicas/03-entorno-de-desarrollo/), en una carpeta por lección con programa:

- [`07-el-editor-y-la-depuracion/`](../../../codigo/02-bases-tecnicas/03-entorno-de-desarrollo/07-el-editor-y-la-depuracion/): un programa con un error a propósito, para encontrarlo con el depurador. Su prueba está marcada como fallo esperado hasta que lo corrijas.
- [`10-http-rest-y-json/`](../../../codigo/02-bases-tecnicas/03-entorno-de-desarrollo/10-http-rest-y-json/): una llamada a un LLM hecha a mano con httpx, sin SDK. Sus pruebas usan un transporte falso, y su prueba `real` necesita una clave.

La práctica no tiene código en esta carpeta: la haces en un repositorio tuyo, fuera del curso. Cómo ejecutar los programas y las pruebas está en el [`README.md` de `codigo/`](../../../codigo/README.md).

---

Anterior: [Módulo 2. Matemáticas para IA](../02-matematicas-para-ia/README.md) · Siguiente: [Módulo 4. Docker y entornos reproducibles](../04-docker-y-entornos-reproducibles/README.md)
