-- Una fila por región: cuántas criaturas tiene y lo peligrosas que son.
select
    region,
    count(*) as criaturas,
    round(avg(nivel_desafio), 1) as nivel_medio,
    max(nivel_desafio) as nivel_maximo,
    count(*) filter (where comportamiento = 'hostil') as hostiles
from {{ ref('stg_criaturas') }}
group by region
order by nivel_medio desc
