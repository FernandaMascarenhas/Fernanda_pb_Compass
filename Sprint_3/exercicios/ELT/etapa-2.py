# 3.2. Etapa 2
# Apresente a média da receita de bilheteria bruta dos principais filmes, 
# considerando todos os atores. Estamos falando aqui da média da coluna Gross.
# =========================================================================================

# Função para ler o arquivo e extrair os dados
def extract_data(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    return lines

# Função para transformar os dados
def transform_data(lines):
    total_gross = 0.0
    count_movies = 0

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
        
        # A coluna 'Gross' está na posição 5 
        gross = float(data[5].strip())  # Convertendo o valor de Gross para float
        
        # Somar o valor de Gross para calcular a média depois
        total_gross += gross
        count_movies += 1
        
       # Calcular a média de Gross
        avg_gross = total_gross / count_movies if count_movies > 0 else 0
    return avg_gross

# Função para carregar e salvar o resultado em um arquivo de texto
def load_data(avg_gross, output_file):
    with open(output_file, 'w') as file:
        file.write(f"A media da receita de bilheteria bruta dos principais filmes eh {avg_gross:.2f} milhoes de dolares.\n")
    print(f"Resultado salvo em {output_file}")

# Caminho do arquivo CSV e do arquivo de saída
file_path = 'actors.csv'
output_file = 'etapa-2.txt'

# Executar o processo ELT
lines = extract_data(file_path)
avg_gross = transform_data(lines)
load_data(avg_gross, output_file)
