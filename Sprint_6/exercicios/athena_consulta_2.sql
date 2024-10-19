WITH decadas AS (
  SELECT 
    nome, 
    FLOOR(ano / 10) * 10 AS decada, 
    SUM(total) as total_frequencia
  FROM meubanco.nomes
  WHERE ano >= 1950
  GROUP BY nome, ano
)
SELECT 
  nome, 
  decada, 
  total_frequencia
FROM (
  SELECT 
    nome, 
    decada, 
    total_frequencia, 
    ROW_NUMBER() OVER (PARTITION BY decada ORDER BY total_frequencia DESC) as ranking
  FROM decadas
)
WHERE ranking <= 3
ORDER BY decada, ranking;
