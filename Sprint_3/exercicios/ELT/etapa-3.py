# 3.3. Etapa 3
# Apresente o ator/atriz com a maior média de receita de bilheteria bruta por filme 
# do conjunto de dados. Considere a coluna Average per Movie para fins de cálculo.
# =========================================================================================

# Função para ler o arquivo e extrair os dados
def extract_data(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    return lines

# Função para transformar os dados
def transform_data(lines):
    max_avg_per_movie = 0.0
    actor_with_max_avg_per_movie = ""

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
        
        # A coluna 'Actor' está na posição 0 e 'Average per Movie' na posição 3
        actor = data[0].strip()
        avg_per_movie = float(data[3].strip())  # Convertendo o valor de Average per Movie para float
                
        # Comparar para encontrar o ator com a maior média de receita por filme
        if avg_per_movie > max_avg_per_movie:
            max_avg_per_movie = avg_per_movie
            actor_with_max_avg_per_movie = actor
        
    return actor_with_max_avg_per_movie, max_avg_per_movie

# Função para carregar e salvar o resultado em um arquivo de texto
def load_data(actor_with_max_avg_per_movie, max_avg_per_movie, output_file):
    with open(output_file, 'w') as file:
        file.write(f"O ator/atriz com a maior média de receita de bilheteria bruta por filme é {actor_with_max_avg_per_movie}, com uma média de {max_avg_per_movie:.2f} milhões de dólares por filme.\n")
    print(f"Resultado salvo em {output_file}")

# Caminho do arquivo CSV e do arquivo de saída
file_path = 'actors.csv'
output_file = 'etapa-3.txt'

# Executar o processo ELT
lines = extract_data(file_path)
actor_with_max_avg_per_movie, max_avg_per_movie = transform_data(lines)
load_data(actor_with_max_avg_per_movie, max_avg_per_movie, output_file)
