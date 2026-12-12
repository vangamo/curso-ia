---
id: 01-01-10
titulo: "Quién es quién hoy"
parte: 01
modulo: 01
nivel: basico
tipo: herramienta
esencial: pendiente
prerrequisitos: [01-01-05, 01-01-09]
volatilidad: volatil
revisado: 2026-12
---

# Quién es quién hoy

## Qué vas a aprender

- Qué empresas desarrollan los modelos más usados, de qué país son y qué ofrece cada una.
- Qué familias de modelos tiene cada empresa: abiertos o cerrados, de qué tamaños y para qué.
- Cómo averiguar por tu cuenta cuál es la versión actual de cada modelo y cómo se comparan.

## La idea clave

Un puñado de empresas de Estados Unidos, China y Europa desarrolla los modelos que hay detrás de casi
todos los chatbots. Los nombres y las versiones cambian cada pocos meses, pero cada empresa mantiene
una estrategia reconocible: modelos cerrados, abiertos o ambos. Conocerla te ayuda a elegir y a
interpretar las novedades.

## Explicación

Esta lección es una foto del panorama en la fecha de revisión que indica su ficha. Se actualiza con
frecuencia, pero si la lees bastante después, algunos datos habrán cambiado. Las categorías que se
usan para describir cada modelo, como abierto o cerrado, grande o pequeño, de razonamiento o
multimodal, se explican en [Familias de modelos](09-familias-de-modelos.md). Si nunca has usado un
chatbot, empieza por [Si nunca has usado un chatbot...](00-si-nunca-has-usado-un-chatbot.md).

A propósito, esta lección nombra las **familias** de modelos de cada empresa, no sus números de
versión. Los números cambian demasiado deprisa; al final verás cómo consultar la versión actual.

### Estados Unidos

| Empresa | Chatbot | Modelos | Estrategia |
| --- | --- | --- | --- |
| OpenAI | ChatGPT | GPT (cerrados) y gpt-oss (abiertos) | Pionera de la IA generativa de consumo. Sus modelos principales son cerrados, en varios tamaños y con modos de razonamiento; también ha publicado algunos modelos abiertos |
| Anthropic | Claude | Claude (cerrados) | Solo modelos cerrados, en varios tamaños. Muy usada en programación, en textos largos y en empresas |
| Google | Gemini | Gemini (cerrados) y Gemma (abiertos) | Modelos multimodales integrados en sus productos, como el buscador, el correo y las herramientas de oficina, y una familia abierta de modelos pequeños |
| Microsoft | Copilot | Modelos de OpenAI y modelos propios | Integra la IA en Windows y en sus herramientas de oficina, sobre todo con modelos de su socio OpenAI |
| Meta | Meta AI | Muse (cerrados y abiertos) y Llama (abiertos) | Su familia Llama fue la referencia de los modelos abiertos. En 2026 la ha sustituido por Muse, con modelos principales cerrados y modelos abiertos pequeños. Su chatbot está integrado en WhatsApp, Instagram y Facebook |
| xAI | Grok | Grok (cerrados) | Integrado en la red social X |

### China

| Empresa | Chatbot | Modelos | Estrategia |
| --- | --- | --- | --- |
| DeepSeek | DeepSeek | DeepSeek (abiertos) | Sorprendió en 2025 con modelos abiertos que se acercaban a los mejores cerrados con mucho menos coste de entrenamiento. Publica sus modelos con licencias muy permisivas |
| Alibaba | Qwen | Qwen (abiertos y cerrados) | Una de las familias abiertas más amplias, con modelos de casi cualquier tamaño, desde algunos que caben en un móvil hasta modelos enormes |
| Moonshot AI | Kimi | Kimi (abiertos) | Modelos abiertos muy grandes, que en 2026 están entre los mejores modelos abiertos en las comparativas |

Que los modelos chinos más conocidos sean abiertos tiene una consecuencia práctica: puedes usar el
modelo sin enviar datos a China, descargándolo y ejecutándolo en tus propios equipos o en un
proveedor europeo. Usar su chatbot, en cambio, sí implica enviar tus conversaciones a sus servidores.

### Europa

| Empresa | Chatbot | Modelos | Estrategia |
| --- | --- | --- | --- |
| Mistral AI (Francia) | Vibe, antes llamado Le Chat | Mistral (abiertos y con licencia propia) | La principal desarrolladora europea de modelos. Combina modelos abiertos con modelos de licencia más restrictiva, y destaca su soberanía europea: guarda los datos en la Unión Europea |
| Proton (Suiza) | Lumo | Modelos abiertos de terceros | No desarrolla modelos propios: ofrece un chatbot centrado en la privacidad, que funciona con modelos abiertos en sus propios servidores |

Europa tiene menos empresas que desarrollen modelos propios que Estados Unidos o China, pero también
juega con otra regla: el **Reglamento europeo de Inteligencia Artificial**, que se aplica a quien
ofrezca sistemas de IA en la Unión Europea, venga de donde venga. Lo verás en la
[Parte VII](../../07-produccion-negocio/README.md).

### Cómo usarlos

Cada modelo se puede usar de varias formas, que irás conociendo a lo largo del curso:

| Forma de uso | Para quién | Dónde se ve en el curso |
| --- | --- | --- |
| El chatbot de la empresa, en la web o en la aplicación | Cualquier usuario | Parte I |
| El servicio para programadores, que se paga por *tokens* | Quien construye aplicaciones | Partes II, V y VI |
| Las plataformas de nube, que ofrecen modelos de varias empresas | Empresas que ya trabajan con esa nube | Partes III y VII |
| Descargar un modelo abierto y ejecutarlo en tu equipo | Quien necesita privacidad o control | Parte V |

### Cómo saber cuál es la versión actual

- **La web de cada empresa** publica sus modelos vigentes, sus precios y su fecha de corte, la fecha
  hasta la que llegan los datos con los que se entrenó cada modelo. Busca su página de "modelos" o de
  documentación para programadores.
- **Comparativas independientes**, como [Artificial Analysis](https://artificialanalysis.ai/), que
  mide la calidad, la velocidad y el precio de los modelos, o [LMArena](https://lmarena.ai/), donde
  los usuarios votan cuál de dos respuestas anónimas prefieren.
- **Repositorios de modelos abiertos**, como [Hugging Face](https://huggingface.co/models), donde se
  publican los modelos abiertos con su licencia y su tamaño.

Al leer una comparativa, recuerda que cada una mide cosas distintas, que las posiciones cambian cada
pocas semanas y que el mejor modelo en general puede no ser el mejor para tu tarea.

## Ejemplos

### En el proyecto conductor

Para generar las fichas de *El Bestiario* podrías usar el chatbot de cualquiera de estas empresas.
Si más adelante quisieras generar miles de fichas desde un programa, compararías el precio por
*token* de un modelo pequeño cerrado con el de ejecutar un modelo abierto en tu propio equipo.

### En el mundo real

Una consultora española que trabaja con datos de clientes de la Unión Europea puede preferir un
proveedor que guarde los datos en Europa, o ejecutar un modelo abierto en su propia nube, aunque el
modelo más potente del momento sea de otra empresa.

### Contraejemplo

Cambiar de chatbot cada vez que sale una noticia sobre un modelo nuevo rara vez compensa. Las
diferencias entre los mejores modelos son pequeñas en las tareas habituales, y aprender bien a usar
uno te aporta más que perseguir al que encabeza la comparativa de esta semana.

## Cuándo sí / cuándo no

**Cuándo sí:**

- Elige por tu tarea y tus restricciones (privacidad, coste, idioma, integración con las
  herramientas que ya usas), no solo por la fama del modelo.
- Prueba dos o tres opciones con tus propios ejemplos antes de decidir para un uso importante.

**Cuándo no:**

- No uses el chatbot de un proveedor para información confidencial sin revisar dónde guarda los datos
  y si los usa para entrenar sus modelos.
- No tomes una comparativa general como prueba de que un modelo será el mejor para tu caso.

## Resumen

- Estados Unidos concentra los modelos cerrados más conocidos; China destaca en modelos abiertos;
  Europa tiene a Mistral AI y opciones centradas en la privacidad.
- La mayoría de las empresas combina modelos cerrados y abiertos, en varios tamaños.
- Los números de versión cambian cada pocos meses: consúltalos en la web de cada empresa y en
  comparativas independientes.
- Elige por tu tarea y tus restricciones, no por la comparativa de la semana.

## Siguiente lección

[Impacto en el trabajo](11-impacto-en-el-trabajo.md)
