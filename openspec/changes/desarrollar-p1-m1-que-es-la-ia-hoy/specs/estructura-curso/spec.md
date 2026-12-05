# Spec Delta

## ADDED Requirements

### Requirement: Materiales de los proyectos conductores
Los materiales comunes de cada proyecto conductor SHALL vivir en la carpeta `proyectos/<slug-del-proyecto>/`, con un `README.md` que los presenta. Esos materiales SHALL crecer con los changes que los necesiten, y las lecciones SHALL enlazarlos en lugar de copiar su contenido.

#### Scenario: Canon de El Bestiario
- **WHEN** una lección usa el mundo canónico de *El Bestiario*
- **THEN** enlaza el material de `proyectos/el-bestiario/` y no reproduce el canon en el texto de la lección

#### Scenario: Material de una sola práctica
- **WHEN** un material solo lo usa una práctica concreta
- **THEN** está en `codigo/`, bajo la ruta de la lección a la que pertenece, y no en `proyectos/`

#### Scenario: Ampliación del canon por un change
- **WHEN** un change de contenido necesita material nuevo del proyecto conductor que usarán otras lecciones
- **THEN** lo añade en la carpeta del proyecto dentro de `proyectos/` y actualiza su `README.md`
