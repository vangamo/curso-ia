---
id: 02-05-10
titulo: "Local o en la nube"
parte: 02
modulo: 05
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [02-05-07, 02-05-08]
volatilidad: estable
revisado: 2026-12
---

# Local o en la nube

## Qué vas a aprender

- Las tres formas de ejecutar un modelo: la API de un proveedor, GPU alquiladas en la nube o un equipo
  propio.
- Los cinco criterios para elegir entre ellas: privacidad, coste, escala, latencia y mantenimiento.
- Cómo hacer la cuenta del coste para saber cuándo compensa cada opción.

## La idea clave

No hay una respuesta única: depende de qué datos manejas, cuánto vas a usar el modelo y quién va a
mantenerlo. La regla práctica es **empezar por la API de un proveedor**, que no exige hardware ni
mantenimiento, y moverse a GPU en la nube o a un equipo propio solo cuando un criterio concreto lo pida:
datos que no pueden salir, un volumen de uso que hace la API cara, o un modelo que el proveedor no ofrece.

## Explicación

### Las tres opciones

**1. La API de un proveedor.** Envías el texto y recibes la respuesta, como en todo el Módulo 1. El
proveedor pone el modelo, el hardware y toda la pila de software. Pagas por *token*. No hay nada que
instalar, y tienes los modelos más capaces del mercado.

**2. GPU alquiladas en la nube.** Alquilas por horas una máquina con GPU en una nube, y ejecutas en ella
un modelo abierto con un motor de inferencia. El modelo lo eliges tú y lo controlas tú, pero también lo
mantienes tú. Pagas por hora, lo uses o no.

**3. Un equipo propio.** Compras el hardware y lo instalas en tu oficina o en tu centro de datos, o usas
el que ya tienes, como hiciste en el Módulo 4. Pagas al comprarlo, y después solo la electricidad y el
mantenimiento.

### Los cinco criterios

**Privacidad.** ¿Pueden los datos salir de tu organización? Con la API, el texto viaja al proveedor. Los
grandes proveedores ofrecen contratos para empresas en los que se comprometen a no usar tus datos para
entrenar y a guardarlos poco tiempo, y a veces a procesarlos en una región concreta. Para muchos casos
basta. Si la ley, un contrato o la política de la empresa prohíbe que ciertos datos salgan, quedan la nube
propia de la empresa o el equipo propio.

**Coste.** La API cobra por uso: no pagas nada si no la usas, y pagas más cuanto más la usas. Una GPU
alquilada cobra por hora: sale a cuenta si la mantienes ocupada. Un equipo propio cuesta mucho al
principio y poco después: sale a cuenta si lo usas mucho durante años. Con poco uso, la API casi siempre
gana.

**Escala.** ¿Cuánto varía el uso? La API absorbe picos sin que hagas nada. Con GPU en la nube, añades
máquinas cuando sube la demanda, pero tienes que gestionarlo. Un equipo propio tiene un techo fijo: lo que
no quepa, espera.

**Latencia.** La API añade el viaje por la red y, a veces, colas en las horas punta del proveedor. Un
modelo local evita la red, pero si el hardware es modesto puede ser mucho más lento, como comprobaste en
el Módulo 4.

**Mantenimiento.** Con la API, el proveedor actualiza el modelo y la pila. Con GPU en la nube o en tu
equipo, tú instalas el motor, actualizas el modelo, vigilas la memoria y arreglas lo que se rompe. Es
trabajo de personas, y es el coste que más se olvida.

| Criterio | API de un proveedor | GPU en la nube | Equipo propio |
| --- | --- | --- | --- |
| Privacidad | Los datos van al proveedor, con contrato | En tu cuenta de nube | No salen de tu organización |
| Coste | Por *token*, sin coste fijo | Por hora, aunque no se use | Compra inicial, luego poco |
| Escala | Absorbe picos sola | Se amplía, gestionándolo tú | Techo fijo |
| Latencia | Red y colas del proveedor | Depende de lo que alquiles | Sin red; depende del hardware |
| Mantenimiento | Ninguno | Alto | Alto, más el hardware |
| Modelos | Los del proveedor, los más capaces | Modelos abiertos | Modelos abiertos que quepan |

### Hacer la cuenta

Para comparar el coste, pasa todo a la misma unidad, por ejemplo euros al mes:

```text
API:            tokens al mes × precio por token
GPU en la nube: horas encendida al mes × precio por hora
Equipo propio:  precio de compra / meses que lo vas a usar + electricidad + horas de mantenimiento
```

Con poco uso, la API gana con diferencia. A medida que el uso crece y se vuelve constante, una GPU
alquilada y ocupada todo el día puede salir más barata. Y con un uso muy alto durante años, o con datos
que no pueden salir, compensa el equipo propio. Haz la cuenta con tus cifras, con los precios de la
lección [El hardware de IA hoy](07-el-hardware-de-ia-hoy.md) y de la página de cada proveedor, y no olvides
las horas de las personas.

Cómo se contratan y se organizan los recursos de IA en la nube se ve en la Parte III, en
[Cloud para IA](../../03-datos/04-cloud-para-ia/README.md). Qué modelos abiertos ejecutar en local, en
la Parte V, en [Modelos abiertos, locales y pequeños](../../05-ia-generativa/08-modelos-abiertos-locales-y-pequenos/README.md).
Y cómo reducir el coste de un sistema en producción, en la Parte VII, en
[Rendimiento y coste](../../07-produccion-negocio/04-rendimiento-y-coste/README.md).

### Combinar

Muchas organizaciones usan varias opciones a la vez. Un modelo pequeño local para los datos sensibles y
las tareas sencillas, y la API de un proveedor para lo que necesita un modelo más capaz. La capa de
proveedores del curso, [`comun/llm.py`](../../../codigo/comun/llm.py), está pensada para eso: el mismo
programa funciona con Ollama o con un proveedor en la nube cambiando una variable de entorno.

## Ejemplos

### En el proyecto conductor

En el Módulo 4 comparaste las dos opciones con *El Bestiario*. El modelo local respondía en local, sin
coste por uso y sin enviar nada fuera, pero tardaba más de un minuto con herramientas y se equivocaba más.
El proveedor en la nube respondía en segundos y acertaba más. Para un proyecto personal con datos de un
mundo inventado, la privacidad no pesa y el uso es bajo: la API es la opción razonable, y el modelo local,
una alternativa para trabajar sin conexión o sin gastar.

### En el mundo real

Una mutua de salud quiere resumir los informes médicos de sus clientes. La ley de protección de datos y
su política interna no permiten enviarlos a un proveedor externo sin garantías muy concretas. El volumen
es alto y constante: miles de informes al día. Después de hacer la cuenta, eligen un servidor propio con
dos GPU de centro de datos y un modelo abierto. Para redactar las comunicaciones comerciales, que no
llevan datos de salud, siguen usando la API de un proveedor.

### Contraejemplo o caso límite

"Local" no significa siempre "más barato". Una empresa pequeña compra un equipo con una GPU potente para
no pagar la API, y lo usa una hora al día. Al cabo de un año ha pagado el equipo, la electricidad y las
tardes que alguien pasó actualizándolo y resolviendo fallos, y con la API habría gastado una fracción.
Sin un uso alto y constante, o una razón de privacidad, la cuenta casi nunca sale a favor del equipo
propio.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Empieza por la API de un proveedor salvo que haya una razón para no hacerlo.
- Pasa a local o a tu nube cuando los datos no puedan salir, o cuando el uso sea alto y constante y la
  cuenta lo justifique.
- Combina opciones cuando distintos datos o tareas tengan necesidades distintas.

**Cuándo no:**

- No compres hardware sin hacer la cuenta con el uso real previsto y las horas de mantenimiento.
- No descartes la API por privacidad sin leer qué garantías ofrece el contrato para empresas.

## Resumen

- Hay tres opciones: la API de un proveedor, GPU alquiladas en la nube y un equipo propio.
- Se eligen por privacidad, coste, escala, latencia y mantenimiento.
- La API gana con poco uso o uso variable; local y nube propia, con datos sensibles o uso alto y
  constante.
- Haz la cuenta en la misma unidad, incluyendo las horas de las personas.
- Combinar opciones es habitual, y la capa de proveedores del curso lo facilita.

## Siguiente lección

[¿Cabe este modelo en tu equipo?](11-cabe-este-modelo-en-tu-equipo.md)
