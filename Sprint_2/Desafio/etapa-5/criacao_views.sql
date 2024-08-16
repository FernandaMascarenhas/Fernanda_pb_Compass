-- View que mostra o total de diárias e valor total pago por cada cliente.
CREATE VIEW vw_total_gasto_cliente AS
SELECT c.nomeCliente, SUM(f.qtdDiaria * f.vlrDiaria) AS totalGasto
FROM fato_locacao f
JOIN dim_cliente c ON f.idCliente = c.idCliente
GROUP BY c.nomeCliente;

-- View que apresenta a quantidade de locações realizadas em cada mês.
CREATE VIEW vw_locacoes_por_mes AS
SELECT d.mes, COUNT(f.idLocacao) AS totalLocacoes
FROM fato_locacao f
JOIN dim_data d ON f.idDataLocacao = d.idData
GROUP BY d.mes;

--View que apresenta o total de locações realizadas por cada vendedor.
CREATE VIEW vw_locacoes_por_vendedor AS
SELECT v.nomeVendedor, COUNT(f.idLocacao) AS totalLocacoes
FROM fato_locacao f
JOIN dim_vendedor v ON f.idVendedor = v.idVendedor
GROUP BY v.nomeVendedor;

-- View que lista os clientes que mais realizaram locações.
CREATE VIEW vw_clientes_mais_frequentes AS
SELECT c.nomeCliente, COUNT(f.idLocacao) AS totalLocacoes
FROM fato_locacao f
JOIN dim_cliente c ON f.idCliente = c.idCliente
GROUP BY c.nomeCliente
ORDER BY totalLocacoes DESC;

-- View que apresenta a média de quilometragem por ano de fabricação dos carros.
CREATE VIEW vw_media_km_por_ano_carro AS
SELECT ca.anoCarro, AVG(f.kmAtualCarro) AS kmMedio
FROM fato_locacao f
JOIN dim_carro ca ON f.idCarro = ca.idCarro
GROUP BY ca.anoCarro;



