---
id: 02-05-11
titulo: "¿Cabe este modelo en tu equipo?"
parte: 02
modulo: 05
nivel: basico
tipo: practica
esencial: pendiente
prerrequisitos: [02-05-04, 02-04-11]
volatilidad: estable
revisado: 2026-12
---

# ¿Cabe este modelo en tu equipo?

## Qué vas a aprender

- Cómo estimar la memoria que necesita un modelo a partir de sus parámetros, su precisión y el contexto.
- Cómo leer desde Python la memoria de tu equipo y de tu GPU.
- Cómo comprobar la estimación con lo que ocupa de verdad un modelo cargado.

**Tiempo de actividad:** de 45 a 60 minutos.

## La idea clave

Antes de descargar un modelo de varios GB, o de comprar un equipo para ejecutarlo, puedes saber si cabe
con una cuenta: **pesos más caché de claves y valores, más un margen**. En esta práctica conviertes esa
cuenta en un programa que la hace por ti, la compara con la memoria de tu equipo y te dice con qué
precisión cabe. Después la pones a prueba con el modelo del Módulo 4, midiendo lo que ocupa de verdad.

## Explicación

El programa de la práctica es
[`memory_calculator.py`](../../../codigo/02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/memory_calculator.py),
con sus pruebas en `test_memory_calculator.py`, en la misma carpeta. Ábrelo en el editor y síguelo paso a
paso. Todas las órdenes se ejecutan desde `codigo/`.

### Paso 1: la fórmula

La estimación tiene tres partes, que viste en [Memoria y VRAM](03-memoria-y-vram.md) y en
[Precisión numérica](04-precision-numerica.md):

```python
def weights_bytes(parameters: float, precision: str) -> float:
    return parameters * BYTES_PER_PARAMETER[precision]


def kv_cache_bytes(model: Model, context: int, kv_bytes: float = KV_CACHE_BYTES) -> float:
    return 2 * model.attention_layers * model.kv_heads * model.head_dim * context * kv_bytes


def total_bytes(model: Model, precision: str, context: int) -> float:
    return (weights_bytes(model.parameters, precision) + kv_cache_bytes(model, context)) * (1 + OVERHEAD)
```

- `BYTES_PER_PARAMETER` da 4 bytes para FP32, 2 para BF16, 1 para INT8 y 0,5 para INT4.
- La caché se guarda en 16 bits, 2 bytes por número, aunque los pesos estén cuantizados: es lo habitual.
- `OVERHEAD` es un margen del 20 % para el motor de inferencia y lo que la fórmula no cuenta.

Para la caché hacen falta datos de la arquitectura de cada modelo. Están en el fichero `config.json` que
publican sus autores en Hugging Face. El programa trae tres, consultados en diciembre de 2026:

| Modelo | Parámetros | Capas con caché | Cabezas de claves y valores | Tamaño de cabeza |
| --- | --- | --- | --- | --- |
| `lfm3-1.7b`, el del Módulo 4 | 1.729 millones | 11 de 24 | 4 | 128 |
| `mistral-7b`, un modelo clásico | 7.248 millones | 32 de 32 | 8 | 128 |
| `qwen3.5-9b` | 9.653 millones | 8 de 32 | 4 | 256 |

Los dos modelos recientes son **híbridos**: solo algunas de sus capas son de atención y guardan caché; el
resto usa otro mecanismo que no la necesita. Por eso, con contextos largos, su caché crece mucho menos que
la de Mistral 7B, aunque tengan un tamaño parecido.

### Paso 2: la memoria del equipo

La función `system_memory()` lee la RAM con psutil, una biblioteca que ya está en las dependencias del
curso. Si encuentra `nvidia-smi`, la herramienta de NVIDIA que viste en el Módulo 4, le pide también la
memoria de la GPU:

```python
result = subprocess.run(
    ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"],
    capture_output=True, text=True,
)
```

Devuelve tres cifras: la RAM total, la RAM disponible ahora y, si la hay, la VRAM. Si tu GPU es de otro
fabricante o tienes memoria unificada, el programa solo verá la RAM, que en un Mac es la misma memoria.

### Paso 3: la recomendación

`best_precision()` prueba las precisiones de más a menos bits y devuelve la primera con la que el modelo
cabe, o `None` si no cabe con ninguna. Ejecútalo con Mistral 7B:

```bash
uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/memory_calculator.py mistral-7b
```

En el portátil de pruebas, con el navegador y el editor abiertos:

```text
Tu equipo: 17.0 GB de RAM, 1.2 GB disponibles; GPU con 2.1 GB

Mistral 7B v0.3, 7.25 mil millones de parámetros, contexto de 4096 tokens
Caché de claves y valores: 0.54 GB
Precisión       Pesos      Total
FP32          29.0 GB    35.4 GB
BF16          14.5 GB    18.0 GB
INT8           7.2 GB     9.3 GB
INT4           3.6 GB     5.0 GB
En la GPU: no cabe con ninguna precisión
En la RAM total: cabe en INT8
En la RAM disponible ahora: no cabe con ninguna precisión
```

La respuesta tiene matices. En la GPU de 2 GB no cabe. En la RAM cabría en INT8 si el equipo no hiciera
nada más, pero con lo que estaba libre en ese momento no cabe ni en INT4: habría que cerrar programas.
Prueba también `--contexto` con valores mayores y `--parametros` con un tamaño cualquiera, por ejemplo
`--parametros 70` para un modelo de 70.000 millones.

### Paso 4: el contraste con el modelo real

Una estimación vale lo que se parezca a la realidad. Levanta el entorno del Módulo 4 y haz una pregunta
al modelo para que Ollama lo cargue en memoria:

```bash
docker compose up -d
docker compose exec ollama ollama run lfm3:1.7b "Hola"
docker compose exec curso uv run python 02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo/memory_calculator.py lfm3-1.7b
```

La última parte del programa pregunta a Ollama, en `/api/ps`, qué modelos tiene cargados y cuánto ocupan.
En el portátil de pruebas:

```text
Tu equipo: 8.3 GB de RAM, 5.7 GB disponibles; sin GPU de NVIDIA

LFM3 1.7B, 1.73 mil millones de parámetros, contexto de 4096 tokens
Caché de claves y valores: 0.09 GB
Precisión       Pesos      Total
FP32           6.9 GB     8.4 GB
BF16           3.5 GB     4.3 GB
INT8           1.7 GB     2.2 GB
INT4           0.9 GB     1.1 GB
En la RAM total: cabe en BF16
En la RAM disponible ahora: cabe en BF16

Ollama tiene cargado lfm3:1.7b: ocupa 1.17 GB de verdad (0.00 GB en la GPU), con contexto de 4096
```

Fíjate en tres cosas:

- **El equipo que ve el programa es el contenedor.** Dentro de Docker, la "RAM total" son los 8,3 GB de
  la máquina virtual de Docker, no los 17 GB del portátil, y la GPU no aparece.
- **La estimación acierta.** El modelo descargado está cuantizado a algo más de 4 bits. La estimación en
  INT4 da 1,1 GB y Ollama informa de 1,17 GB: el margen cubre la diferencia.
- **El proceso ocupa algo más.** `docker stats` mostró que el contenedor de Ollama usaba 1,5 GiB, unos
  1,6 GB: además del modelo, está el propio programa. Por eso conviene dejar margen.

Repite la estimación con `--contexto 32768`: la caché pasa de 0,09 a 0,74 GB, y el total en INT4, de 1,1 a
1,9 GB.

Si no usas Docker, con Ollama instalado en tu sistema el programa funciona igual desde `codigo/` con
`uv run`, porque busca Ollama en `localhost`.

### Paso 5: las pruebas

Las pruebas comprueban la fórmula con valores que puedes calcular a mano. Por ejemplo, 7.000 millones de
parámetros ocupan 28 GB en FP32, y la caché de Mistral 7B es exactamente 131.072 bytes por *token*:

```python
def test_kv_cache_of_a_classic_model():
    # Mistral 7B: 2 x 32 capas x 8 cabezas x 128 x 2 bytes = 131.072 bytes por token
    mistral = MODELS["mistral-7b"]
    assert kv_cache_bytes(mistral, 1) == 131_072
```

Otras comprueban que la recomendación elige la precisión más alta que cabe, y que el programa no falla
si Ollama no está en marcha. Ejecútalas:

```bash
uv run pytest 02-bases-tecnicas/05-hardware-y-arquitectura/11-cabe-este-modelo-en-tu-equipo
```

Las siete pasan sin necesidad de Docker, de Ollama ni de una GPU.

> **En tu empresa, esto es...** dimensionar el servidor de un modelo interno antes de comprarlo o
> alquilarlo. Con los parámetros del modelo, la precisión, el contexto que usaréis y cuántas
> conversaciones atenderá a la vez, sabes cuánta memoria necesitas y qué GPU encajan, antes de gastar un
> euro.

## Ejemplos

### En el proyecto conductor

Con el programa puedes decidir qué modelo usar para *El Bestiario* en tu equipo. Si tienes una GPU de 8
GB, Qwen3.5 9B en INT4 necesita unos 6 GB según la calculadora: cabe, y será más capaz que el modelo del
Módulo 4. Para cambiarlo, descárgalo con `ollama pull qwen3.5:9b` y pon `qwen3.5:9b` en `LLM_MODEL`; el
agente del Módulo 1 funcionará igual, porque el modelo admite herramientas.

### En el mundo real

Un equipo de soporte quiere un modelo de 32.000 millones de parámetros que atienda a 20 agentes a la vez,
con conversaciones de hasta 16.000 *tokens*. Los pesos en INT4 ocupan unos 16 GB, pero la caché es por
conversación: 20 cachés suman decenas de GB más. La calculadora, ampliada con el número de conversaciones,
les muestra que una GPU de 32 GB no basta y que necesitan una de centro de datos.

### Contraejemplo o caso límite

La calculadora da memoria, no velocidad. Que un modelo quepa en la RAM no significa que vaya a ser
utilizable: un modelo de 30 GB en la RAM de un portátil puede generar un *token* cada pocos segundos, por
el ancho de banda de la memoria. Antes de dar un modelo por bueno, pruébalo con tus propias preguntas y
mide el tiempo.

## Pruébalo

1. Ejecuta la calculadora con los tres modelos en tu equipo. ¿Cuál cabe en tu GPU, si la tienes? ¿Y en
   tu RAM disponible?
2. Haz el contraste del paso 4 con el modelo del Módulo 4 y compara la estimación con lo que dice Ollama
   y con `docker stats`.
3. Busca en Hugging Face el `config.json` de otro modelo abierto, añádelo a `MODELS` con sus datos y
   escribe una prueba que compruebe su caché para un *token*.
4. Reto: añade una opción `--conversaciones` que multiplique la caché por el número de conversaciones
   simultáneas, con su prueba. ¿Cuántas conversaciones de 4.096 *tokens* caben en tu equipo con el modelo
   del Módulo 4?

## Cuándo sí / cuándo no

**Cuándo sí:**

- Usa la calculadora antes de descargar un modelo grande o de comprar o alquilar hardware.
- Contrasta siempre la estimación con una medida real cuando puedas.

**Cuándo no:**

- No la uses para entrenar: entrenar necesita unas 8 veces más memoria, como viste en
  [Entrenar frente a inferir](05-entrenar-frente-a-inferir.md).
- No la tomes como exacta al megabyte: es una estimación con margen.

## Resumen

- La memoria de un modelo es pesos más caché de claves y valores, más un margen.
- Los pesos dependen de los parámetros y la precisión; la caché, de la arquitectura y del contexto.
- psutil lee la RAM y `nvidia-smi` la memoria de una GPU de NVIDIA.
- La estimación para el modelo del Módulo 4 coincidió con lo que medía Ollama.
- Que un modelo quepa no dice lo rápido que irá.

## Siguiente lección

[Repaso](12-repaso.md)
