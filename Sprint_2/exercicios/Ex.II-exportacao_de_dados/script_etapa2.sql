-- CodEditora  NomeEditora  QuantidadeLivros
SELECT 
	e.codeditora AS CodEditora,
	e.nome AS NomeEditora,
	COUNT(l.cod) AS  QuantidadeLivros
FROM 
	livro l 
JOIN
	editora e ON l.editora = e.codeditora 
GROUP BY 
	e.nome 
ORDER BY 
	QuantidadeLivros DESC 
LIMIT 5

