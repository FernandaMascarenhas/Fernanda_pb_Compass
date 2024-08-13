-- CodLivro  Titulo  CodAutor  NomeAutor  Valor  CodEditora  NomeEditora
SELECT 
	l.cod AS CodLivro, 
	l.titulo AS Titulo,
	l.autor AS CodAutor,
	a.nome AS NomeAutor,
	l.valor AS Valor,
	l.editora AS CodEditora, 
	e.nome AS NomeEditora
FROM 
	livro l 
JOIN 
	autor a ON a.codautor = l.autor 
JOIN 
	editora e ON e.codeditora = l.editora 
ORDER BY 
	l.valor DESC 
LIMIT 10
