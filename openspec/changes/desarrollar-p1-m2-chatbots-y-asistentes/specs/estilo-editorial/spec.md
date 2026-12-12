# Spec Delta

## ADDED Requirements

### Requirement: Servicios de pago en las prácticas
Toda práctica SHALL poder hacerse de alguna forma con un plan gratuito. Si la forma principal de hacerla exige un plan de pago, la lección SHALL avisarlo al principio de "Pruébalo" y SHALL ofrecer una alternativa con un plan gratuito, aunque sea más limitada.

#### Scenario: Práctica con plan gratuito
- **WHEN** una práctica funciona con el plan gratuito de al menos un servicio
- **THEN** la lección no lleva ningún aviso sobre pagos

#### Scenario: Práctica que exige un plan de pago
- **WHEN** la forma principal de hacer una práctica necesita un plan de pago
- **THEN** "Pruébalo" empieza con un aviso que lo dice y describe una alternativa con un plan gratuito, y explica qué se pierde con ella

#### Scenario: Función solo de pago en una lección que no es práctica
- **WHEN** una lección de concepto o de herramienta presenta una función que solo existe en planes de pago
- **THEN** lo indica, y su "Pruébalo", si lo tiene, es opcional y lo dice
