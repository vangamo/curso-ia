-- Primera capa: las columnas que usan los demás modelos, con nombres claros.
select
    id,
    nombre,
    region,
    tipo,
    tamano,
    comportamiento,
    fuerza + agilidad + astucia + resistencia + magia as suma_atributos,
    len(rasgos) as numero_de_rasgos,
    nivel_desafio
from {{ source('bestiario', 'catalogo') }}
