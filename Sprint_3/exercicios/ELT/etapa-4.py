# 3.4. Etapa 4
# A coluna #1 Movie contém o filme de maior bilheteria em que o ator atuou. 
# Realize a contagem de aparições destes filmes no dataset, listando-os ordenados 
# pela quantidade de vezes em que estão presentes. Considere a ordem decrescente e, 
# em segundo nível, o nome do filme.
# =========================================================================================

# Função para ler o arquivo e extrair os dados
def extract_data(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    return lines

# Função para transformar os dados
def transform_data(lines):
    movie_count = {}  # Dicionário para armazenar a contagem dos filmes

    # Ignorar a primeira linha (cabeçalho) e iterar sobre as linhas restantes
    for line in lines[1:]:
        # Remover espaços extras e quebras de linha
        line = line.strip()
        
        # Separar os dados por vírgula, tratando os casos onde há vírgulas dentro de aspas
        data = []
        current = ""
        inside_quotes = False
        
        for char in line:
            if char == '"':
                inside_quotes = not inside_quotes
            elif char == ',' and not inside_quotes:
                data.append(current.strip())
                current = ""
            else:
                current += char
        data.append(current.strip())  # Adicionar o último campo após a última vírgula
        
        # A coluna '#1 Movie' está no índice 4 (baseado no dicionário de dados fornecido)
        movie = data[4]
        
        # Contar as aparições dos filmes
        if movie in movie_count:
            movie_count[movie] += 1
        else:
            movie_count[movie] = 1
    
    # Ordenar os filmes pela contagem de forma decrescente e, em caso de empate, pelo nome do filme
    sorted_movies = sorted(movie_count.items(), key=lambda x: (-x[1], x[0]))
    
    return sorted_movies

# Função para carregar e salvar o resultado em um arquivo de texto
def load_data(sorted_movies, output_file):
    with open(output_file, 'w') as file:
        for movie, count in sorted_movies:
            file.write(f'{movie}: {count} vezes\n')
    print(f"Resultado salvo em {output_file}")

# Caminho do arquivo CSV e do arquivo de saída
file_path = 'actors.csv'
output_file = 'etapa-4.txt'

# Executar o processo ELT
lines = extract_data(file_path)
sorted_movies = transform_data(lines)
load_data(sorted_movies, output_file)
