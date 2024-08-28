# 3.1. Etapa 1
# Apresente o ator/atriz com maior número de filmes e a respectiva quantidade. 
# A quantidade de filmes encontra-se na coluna Number of movies do arquivo.
# =========================================================================================

# Função para ler o arquivo e extrair os dados
def extract_data(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    return lines

# Função para transformar os dados e encontrar o ator/atriz com maior número de filmes
def transform_data(lines):
    max_movies = 0
    actor_with_max_movies = ""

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
        
        # A coluna 'Actor' está na posição 0 e 'Number of Movies' na posição 2
        actor = data[0].strip()
        num_movies = int(data[2].strip())
        
        # Comparar para encontrar o ator com o maior número de filmes
        if num_movies > max_movies:
            max_movies = num_movies
            actor_with_max_movies = actor

    return actor_with_max_movies, max_movies

# Função para carregar e salvar o resultado em um arquivo de texto
def load_data(actor, num_movies, output_file):
    with open(output_file, 'w') as file:
        file.write(f"O ator/atriz com o maior numero de filmes eh {actor}, com {num_movies} filmes.\n")
    print(f"Resultado salvo em {output_file}")

# Caminho do arquivo CSV e do arquivo de saída
file_path = 'actors.csv'
output_file = 'etapa-1.txt'

# Executar o processo ELT
lines = extract_data(file_path)
actor, num_movies = transform_data(lines)
load_data(actor, num_movies, output_file)
