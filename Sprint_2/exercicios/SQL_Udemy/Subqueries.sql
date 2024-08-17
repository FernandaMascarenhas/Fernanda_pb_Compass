-- EXERCÍCIOS ########################################################################

-- (Exercício 1) Crie uma coluna calculada com o número de visitas realizadas por cada
-- cliente da tabela sales.customers
WITH numero_de_visitas AS (
    SELECT customer_id, COUNT(*) AS n_visitas
    FROM sales.funnel
    GROUP BY customer_id
)
SELECT
    c.*,
    n_visitas
FROM sales.customers c
LEFT JOIN numero_de_visitas n
    ON c.customer_id = n.customer_id;

