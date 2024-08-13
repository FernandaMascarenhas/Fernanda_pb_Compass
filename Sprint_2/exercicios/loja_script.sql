-- Ex 8) Apresente a query para listar o código e o nome do vendedor com maior número de vendas (contagem), 
--       e que estas vendas estejam com o status concluída.
SELECT vdd.cdvdd , vdd.nmvdd
FROM tbvendedor vdd 
JOIN (
	SELECT cdvdd, COUNT(*) as total_vendas 
	FROM tbvendas
	WHERE status = 'Concluído' AND deletado = 0
    GROUP BY cdvdd
) vendas ON vdd.cdvdd = vendas.cdvdd 
ORDER BY vendas.total_vendas DESC 
LIMIT 1

-- Ex 9) Apresente a query para listar o código e nome do produto mais vendido entre as datas 
--       de 2014-02-03 até 2018-02-02, e que estas vendas estejam com o status concluída.
SELECT cdpro, nmpro
FROM tbvendas
WHERE 
    dtven BETWEEN '2014-02-03' AND '2018-02-02'
    AND status = 'Concluído'
GROUP BY cdpro, nmpro
ORDER BY SUM(qtd) DESC
LIMIT 1

-- Ex 10) Calcule a comissão de todos os vendedores, considerando todas as vendas armazenadas na base de dados com status concluído.
SELECT 
    vdd.nmvdd AS vendedor,
    SUM(v.qtd * v.vrunt) AS valor_total_vendas,
    ROUND(SUM(v.qtd * v.vrunt * vdd.perccomissao)/100, 2) AS comissao
FROM 
    tbvendas v
JOIN 
    tbvendedor vdd ON vdd.cdvdd = v.cdvdd
WHERE 
    v.status = 'Concluído'
GROUP BY 
    vdd.nmvdd, vdd.perccomissao
ORDER BY 
    comissao DESC;

-- Ex 11) Apresente a query para listar o código e nome cliente com maior gasto na loja.
SELECT cdcli, nmcli, 
	SUM(qtd * vrunt) AS gasto 
FROM tbvendas v
WHERE status = 'Concluído' AND deletado = '0'
GROUP BY cdcli, nmcli
ORDER BY gasto DESC
LIMIT 1

-- Ex 12) Apresente a query para listar código, nome e data de nascimento dos dependentes 
--        do vendedor com menor valor total bruto em vendas (não sendo zero).
WITH VendasPorVendedor AS (
    SELECT 
        cdvdd,
        SUM(qtd * vrunt) AS valor_total_vendas
    FROM tbvendas
    WHERE status = 'Concluído'
    GROUP BY cdvdd
    HAVING SUM(qtd * vrunt) > 0
    ORDER BY valor_total_vendas
    LIMIT 1
)
SELECT
    dep.cddep,
    dep.nmdep,
    dep.dtnasc,
    VendasPorVendedor.valor_total_vendas
FROM tbdependente dep
JOIN VendasPorVendedor ON dep.cdvdd = VendasPorVendedor.cdvdd
   
-- Ex 13) Apresente a query para listar os 10 produtos menos vendidos pelos canais de E-Commerce ou Matriz.
SELECT 
    cdpro,
    nmcanalvendas,
    nmpro,
    SUM(qtd) AS quantidade_vendas
FROM 
    tbvendas
WHERE 
    status = 'Concluído'
    AND nmcanalvendas IN ('Ecommerce', 'Matriz')
GROUP BY cdpro, nmcanalvendas, nmpro
ORDER BY quantidade_vendas 
LIMIT 10

-- Ex 14) Apresente a query para listar o gasto médio por estado da federação.
SELECT estado,
    ROUND(AVG(qtd * vrunt), 2) AS gastomedio
FROM 
    TBVENDAS
WHERE 
    status = 'Concluído'
GROUP BY 
    estado
ORDER BY 
    gastomedio DESC;

-- Ex 15) Apresente a query para listar os códigos das vendas identificadas como deletadas.
SELECT cdven 
FROM tbvendas 
WHERE deletado = '1'

-- Ex 16) Apresente a query para listar a quantidade média vendida de cada produto agrupado por estado da federação.   
SELECT 
    estado,
    nmpro AS nmprod,
    ROUND(AVG(qtd), 4) AS quantidade_media
FROM 
    tbvendas t 
WHERE 
    status = 'Concluído'
GROUP BY 
    estado, nmpro
ORDER BY 
    estado, nmprod;
