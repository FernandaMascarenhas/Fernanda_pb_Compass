-- EX. 1) Apresente a query para listar todos os livros publicados após 2014.
SELECT *
FROM livro
WHERE publicacao > '2014-12-31'
ORDER BY cod 

-- EX. 2) Apresente a query para listar os 10 livros mais caros.
SELECT titulo, valor
FROM livro
ORDER BY valor DESC 
LIMIT 10

-- EX. 3) Listar as 5 editoras com mais livros na biblioteca.
-- quantidade, nome, estado, cidade
SELECT 
    COUNT(l.cod) AS quantidade,
    e.nome AS nome,
    en.estado AS estado,
    en.cidade AS cidade
FROM 
    livro l
JOIN 
    editora e ON l.editora = e.codEditora
JOIN 
    endereco en ON e.endereco = en.codEndereco
GROUP BY 
    e.nome, en.estado, en.cidade
ORDER BY 
    quantidade DESC
LIMIT 5;

-- EX. 4) Apresente a query para listar a quantidade de livros publicada por cada autor.
SELECT 
    a.codAutor AS codautor,
    a.nome AS nome,
    a.nascimento AS nascimento,
    COUNT(l.cod) AS quantidade
FROM 
    autor a 
LEFT JOIN 
    livro l ON a.codAutor = l.autor
GROUP BY 
    a.codAutor, a.nome, a.nascimento
ORDER BY 
    a.nome;

-- EX. 5) Apresente a query para listar o nome dos autores que publicaram livros através 
--        de editoras NÃO situadas na região sul do Brasil.
SELECT DISTINCT 
	a.nome AS nome
FROM 
	autor a 
JOIN 
	livro l ON a.codAutor = l.autor
JOIN 
	editora e ON l.editora = e.codEditora
JOIN
	endereco en ON e.endereco = en.codEndereco
WHERE 
	en.estado NOT IN ('RIO GRANDE DO SUL', 'SANTA CATARINA', 'PARANÁ')
ORDER BY 
    a.nome;
   
-- EX. 6) Apresente a query para listar o autor com maior número de livros publicados.
SELECT 
	a.codAutor AS codautor,
	a.nome AS nome,
	COUNT(l.cod) AS quantidade_publicacoes
FROM 
	autor a 
JOIN 
	livro l ON a.codAutor = l.autor
GROUP BY 
    a.codAutor, a.nome
ORDER BY 
    quantidade_publicacoes DESC
LIMIT 1;
   
-- EX. 7) Apresente a query para listar o nome dos autores com nenhuma publicação.
SELECT 
    a.nome AS nome
FROM 
    autor a 
LEFT JOIN 
    livro l ON a.codAutor = l.autor
WHERE 
    l.cod IS NULL
ORDER BY 
    a.nome;
