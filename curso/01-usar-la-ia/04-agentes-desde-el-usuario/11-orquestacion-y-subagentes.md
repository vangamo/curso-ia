---
id: 01-04-11
titulo: 'Orquestación y subagentes'
parte: 01
modulo: 04
nivel: basico
tipo: teoria
esencial: pendiente
prerrequisitos: [01-04-03]
volatilidad: estable
revisado: 2026-12
---

# Orquestación y subagentes

## Qué vas a aprender

- Qué hacen un orquestador y sus subagentes, y por qué cada subagente trabaja con su propio contexto.
- Cuándo compensa repartir una tarea entre varios agentes y cuándo no.
- Cómo escribir un encargo que se pueda repartir bien.

## La idea clave

Un **[orquestador](../../glosario.md#o)** es un agente que divide un encargo grande en partes, encarga
cada parte a un **[subagente](../../glosario.md#s)** y reúne los resultados. Cada subagente trabaja con
un contexto limpio y pequeño, solo con lo que necesita su parte, y a menudo en paralelo con los demás.
Compensa cuando las partes son independientes; si cada parte depende de las otras, un solo agente lo hace
mejor.

## Explicación

### El problema: un agente con demasiado que recordar

En el Módulo 1 viste que todo lo que un modelo tiene en cuenta cabe en su
[ventana de contexto](../01-que-es-la-ia-hoy/06-la-ventana-de-contexto.md), y que cuando se llena, la
calidad baja. Un agente que trabaja durante mucho tiempo la va llenando con cada vuelta del
[bucle interno](02-el-bucle-interno-observar-razonar-actuar.md): las páginas que ha leído, los archivos,
los resultados de cada herramienta. Si el encargo es grande, por ejemplo, analizar cincuenta empresas,
llega un momento en que el agente tiene tanto en el contexto que pierde detalles de las primeras.

La solución es la misma que en un equipo humano: repartir el trabajo.

### Cómo funciona

```mermaid
flowchart TB
    E[Encargo] --> O[Orquestador:<br/>divide y planifica]
    O --> S1[Subagente 1<br/>parte A]
    O --> S2[Subagente 2<br/>parte B]
    O --> S3[Subagente 3<br/>parte C]
    S1 --> R[Orquestador:<br/>reúne y revisa]
    S2 --> R
    S3 --> R
    R --> F[Resultado]
```

1. **Dividir.** El orquestador lee el encargo y decide las partes. Por ejemplo, una por empresa, una por
   capítulo o una por región.
2. **Encargar.** A cada subagente le da un encargo propio, con solo la información de su parte y las
   instrucciones comunes, como el formato del resultado.
3. **Trabajar.** Cada subagente es un agente completo, con sus dos bucles. Trabaja con su contexto limpio,
   sin ver lo que hacen los demás, y a menudo todos a la vez.
4. **Reunir y revisar.** Cada subagente devuelve un resultado resumido. El orquestador los junta, revisa
   que encajen entre sí y con el encargo, y, si algo falla, vuelve a encargar esa parte. Es el
   [bucle externo](03-el-bucle-externo-planificar-revisar-repetir.md) del orquestador.

El orquestador no ve todo lo que leyó cada subagente, solo lo que le devuelve. Por eso su contexto se
mantiene pequeño aunque el trabajo total sea enorme.

### Cuándo compensa

Repartir tiene ventajas y costes. Las ventajas: más rapidez, porque las partes van en paralelo, y más
calidad en cada parte, porque cada subagente se concentra en la suya. Los costes: más cuota de uso, porque
hay varios agentes trabajando, y el riesgo de que las partes no encajen, porque ningún subagente ve a los
demás.

| Compensa | No compensa |
| --- | --- |
| Las partes son independientes: cada empresa, cada región o cada documento se puede hacer sin mirar los demás | Cada paso depende del anterior, como un razonamiento o una historia que se construye paso a paso |
| Hay muchas partes parecidas, con el mismo formato de resultado | La tarea es pequeña y cabe sin problemas en el contexto de un agente |
| Cada parte necesita leer mucho material propio | Lo difícil es la coherencia del conjunto, como el tono de un texto único |

### El encargo que se reparte bien

El orquestador hace un buen reparto cuando el encargo le da tres cosas:

- **El criterio de división**: "un capítulo por región" es mejor que dejarle decidir.
- **El formato común**: la plantilla o la estructura que deben seguir todos los resultados. Sin ella,
  cada subagente entrega algo distinto y la revisión final se complica.
- **La revisión de conjunto**: qué debe comprobar al reunir los resultados, como "que no haya
  contradicciones entre capítulos" o "que la tabla final tenga una fila por empresa".

Es lo mismo que necesita un jefe de proyecto para repartir un trabajo en su equipo. Los patrones más
elaborados, como subagentes con papeles distintos que revisan el trabajo de otros, los verás con código
en el [módulo de multiagente de la Parte VI](../../06-construir-aplicaciones/12-multiagente-y-automatizacion-inteligente/README.md).

## Ejemplos

### En el proyecto conductor

Quieres un informe sobre las fuentes antiguas de las 22 criaturas del canon. Un solo agente leería
fuentes de siete tradiciones distintas y, al llegar a la mesopotámica, tendría el contexto lleno de
sagas islandesas. Con un orquestador, el encargo se divide por región: siete subagentes, cada uno con la
parte del canon de su región y las fichas de sus criaturas, como la del
[anzû](../../../proyectos/el-bestiario/criaturas/anzu.md). Cada uno devuelve su apartado con el mismo
formato, y el orquestador comprueba que las 22 criaturas están y que no se repite ninguna fuente con
datos distintos. Es la idea de la práctica de este módulo.

### En el mundo real

Una consultora tiene que analizar las memorias anuales de cuarenta empresas de un sector y comparar cinco
indicadores. Un agente orquestador lanza cuarenta subagentes, uno por memoria, con la misma tabla de
cinco indicadores que rellenar. En unos minutos tiene las cuarenta filas, revisa que no falte ninguna y
señala las memorias en las que un indicador no aparece, para que una persona las mire.

### Contraejemplo o caso límite

Alguien pide a un orquestador que escriba un relato corto repartiendo una escena por subagente. Cada
subagente escribe su escena sin leer las demás: un personaje cambia de nombre, otro muere en la escena 2 y
aparece en la 4, y el tono salta de cómico a solemne. El orquestador intenta coserlo y el resultado no
tiene arreglo. La historia necesitaba que cada parte conociera las anteriores: un solo agente, o una
persona, lo habría hecho mejor.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Cuando el encargo se divide en partes independientes, numerosas y parecidas.
- Cuando cada parte necesita leer mucho material que no necesitan las demás.

**Cuándo no:**

- Cuando la tarea es pequeña o la coherencia del conjunto es lo más difícil.
- Cuando tu cuota de uso es justa: varios subagentes gastan mucho más que un agente.

## Resumen

- Un orquestador divide el encargo, lo reparte entre subagentes y reúne y revisa los resultados.
- Cada subagente trabaja con un contexto limpio y pequeño, a menudo en paralelo.
- Compensa con partes independientes y parecidas; no compensa cuando cada parte depende de las demás.
- Un buen encargo da el criterio de división, el formato común y la revisión de conjunto.

## Siguiente lección

[Los subagentes en los agentes de hoy](12-los-subagentes-en-los-agentes-de-hoy.md)
