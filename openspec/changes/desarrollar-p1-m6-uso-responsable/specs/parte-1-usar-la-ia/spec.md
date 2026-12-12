# Spec Delta

## MODIFIED Requirements

### Requirement: Módulo Uso responsable
El módulo SHALL cubrir la privacidad (qué información no compartir con un asistente), la verificación de respuestas, los sesgos visibles, nociones básicas de propiedad intelectual sobre contenido generado y la transparencia sobre el uso de IA. Es la primera pasada del hilo de ética del curso.

#### Scenario: Objetivo del módulo
- **WHEN** el alumno termina el módulo
- **THEN** aplica criterios básicos de uso responsable antes de compartir información o publicar contenido generado

#### Scenario: Gancho práctico
- **WHEN** el alumno completa la práctica del módulo
- **THEN** dispone de una lista de comprobación personal de uso responsable

#### Scenario: Lecciones del módulo
- **WHEN** se consulta el contenido del módulo
- **THEN** consta de estas lecciones, en este orden: 01 "Qué no compartir con un asistente", 02 "Los controles de privacidad en los chatbots de hoy", 03 "Verificar respuestas", 04 "Sesgos visibles", 05 "Delegar sin perder práctica", 06 "Propiedad intelectual del contenido generado", 07 "Transparencia: cuándo decir que usas IA", 08 "Crea tu lista de comprobación" (`practica`) y 09 "Repaso"

#### Scenario: Concepto y herramienta en la privacidad
- **WHEN** el módulo trata la privacidad, en las lecciones 01 y 02
- **THEN** la lección 01 explica qué información no compartir y por qué, con `tipo: teoria` y `volatilidad: estable`, sin depender de un producto concreto, y la lección 02 muestra los controles de privacidad de al menos dos *chatbots* de proveedores distintos, uno de ellos europeo, con `tipo: herramienta`, `volatilidad: volatil` y la lección 01 en sus `prerrequisitos`; la lección 02 enlaza las lecciones de memoria y conversaciones temporales del Módulo 2 en lugar de repetirlas

#### Scenario: Lecciones de concepto sin producto
- **WHEN** una lección del módulo no es de herramienta
- **THEN** es `volatilidad: estable`, no depende de un producto concreto y, si necesita uno como ejemplo, enlaza la lección de herramienta correspondiente

#### Scenario: Qué no compartir
- **WHEN** el alumno llega a la lección "Qué no compartir con un asistente"
- **THEN** encuentra las categorías de información que no conviene compartir (datos personales propios y de terceros, datos especialmente sensibles como la salud, información confidencial de su empresa, credenciales y claves) con un ejemplo de cada una, qué ocurre con lo que escribe o sube a un servicio (se guarda, puede usarse para entrenar, puede leerlo una persona) y alternativas para hacer la tarea sin compartirlo, como anonimizar o resumir

#### Scenario: Verificación sistemática
- **WHEN** el alumno llega a la lección "Verificar respuestas"
- **THEN** encuentra un método de verificación en pasos (separar las afirmaciones que se pueden comprobar, decidir cuáles importan, comprobarlas en fuentes independientes del modelo y comprobar que las fuentes citadas existen y dicen lo que el modelo afirma), con criterios para decidir cuánto verificar según lo que está en juego, y enlaza la lección de alucinaciones del Módulo 1 sin repetirla

#### Scenario: Sesgos visibles
- **WHEN** el alumno llega a la lección "Sesgos visibles"
- **THEN** encuentra cómo se manifiestan los sesgos en el texto y en las imágenes que genera un modelo, una técnica para detectarlos (cambiar en la petición un rasgo de una persona, como el género o el origen, y comparar las respuestas) y qué hacer al detectarlos, y enlaza la Parte VII para su auditoría y medición

#### Scenario: Delegar sin perder práctica
- **WHEN** el alumno llega a la lección "Delegar sin perder práctica"
- **THEN** encuentra la pérdida de práctica que anunció la lección de impacto en el trabajo del Módulo 1 y la confianza excesiva en lo que produce la IA, con señales para reconocerlas y criterios para decidir qué tareas seguir haciendo sin IA

#### Scenario: Nociones de propiedad intelectual sin asesoría
- **WHEN** una lección del módulo trata la propiedad intelectual del contenido generado
- **THEN** da nociones generales (de quién es lo que genera la IA, qué dicen las condiciones del servicio, el riesgo de reproducir obras, estilos de artistas vivos o personajes protegidos y por qué el curso usa materiales de dominio público), sin presentarse como asesoría legal, dice cuándo consultar la política de la empresa o a un profesional y enlaza la Parte III para el detalle

#### Scenario: Transparencia sobre el uso de IA
- **WHEN** el alumno llega a la lección "Transparencia: cuándo decir que usas IA"
- **THEN** encuentra criterios para decidir cuándo decir que ha usado IA (quién lo recibirá, qué espera, cuánto ha aportado la IA y qué exigen la ley, la empresa o el centro educativo), formas de hacerlo según el caso y la obligación europea de advertir del contenido generado o manipulado, sin detallar el reglamento

#### Scenario: Lista de comprobación personal
- **WHEN** el alumno hace la práctica "Crea tu lista de comprobación"
- **THEN** escribe una lista con tres apartados (antes de compartir, antes de usar una respuesta y antes de publicar), con preguntas de sí o no adaptadas a su vida o a su trabajo, y la aplica a un caso real: la guía del mundo de *El Bestiario* del Módulo 4 antes de publicarla o un trabajo propio, anotando qué cambió al aplicarla

#### Scenario: Promesas de los módulos anteriores
- **WHEN** una lección de los Módulos 1 a 5 remite al Módulo 6 para un tema
- **THEN** una lección concreta del Módulo 6 lo trata, y el enlace de la lección anterior apunta a esa lección en lugar de al `README.md` del módulo

#### Scenario: Sin repetir los Módulos 1 a 5
- **WHEN** una lección del módulo necesita las alucinaciones, los sesgos y la privacidad del Módulo 1, la memoria, las conversaciones temporales o la generación de imágenes del Módulo 2, la inyección de *prompt* del Módulo 4 o los datos que salen de un flujo del Módulo 5
- **THEN** enlaza la lección que lo explica en lugar de volver a explicarlo

#### Scenario: Primera pasada del hilo de ética
- **WHEN** una lección del módulo toca la legislación de protección de datos, el Reglamento Europeo de IA, las licencias de datos y modelos o la medición de sesgos
- **THEN** lo trata desde el punto de vista del usuario, sin detallar artículos ni obligaciones de quien desarrolla sistemas, y enlaza el módulo correspondiente de la Parte III (Privacidad, legislación y propiedad intelectual) o de la Parte VII (Ética aplicada y cumplimiento)
