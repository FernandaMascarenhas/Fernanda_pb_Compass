-- EXERCÍCIOS ########################################################################

-- (Exercício 1) Identifique quais as marcas de veículo mais visitada na tabela sales.funnel
SELECT
    p.brand,
    COUNT(f.visit_id) AS "total_visitas"
FROM
    sales.funnel f
JOIN
    sales.products p ON f.product_id = p.product_id
GROUP BY
    p.brand
ORDER BY
    total_visitas DESC;

-- (Exercício 2) Identifique quais as lojas de veículo mais visitadas na tabela sales.funnel
SELECT 
	s.store_name, 
	COUNT(f.visit_id) AS total_visits
FROM sales.funnel f
JOIN stores s ON f.store_id = s.store_id
GROUP BY s.store_name
ORDER BY total_visits DESC;

-- (Exercício 3) Identifique quantos clientes moram em cada tamanho de cidade (o porte da cidade
-- consta na coluna "size" da tabela temp_tables.regions)
SELECT 
	r.size, 
	COUNT(*) AS contagem
FROM sales.customers c
LEFT JOIN temp_tables.regions r 
	ON LOWER(c.city) = LOWER(r.city) 
	AND LOWER(c.state) = LOWER(r.state)
GROUP BY r.size
ORDER BY contagem;
