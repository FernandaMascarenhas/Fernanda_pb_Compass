# 3.5. Etapa 5
# Apresente a lista dos atores ordenada pela receita bruta de bilheteria de seus 
# filmes (coluna Total Gross), em ordem decrescente.

# Ao escrever no arquivo, considere o padrão de saída 
# (nome do ator) - (receita total bruta), adicionando um resultado a cada linha.
# =========================================================================================

# Função para ler o arquivo e extrair os dados
def extract_data(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    return lines

# Função para transformar os dados e ordenar os atores pela receita total bruta
def transform_data(lines):
    actors_gross = []  # Lista para armazenar os dados dos atores e suas receitas brutas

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
        
        # A coluna 'Actor' está no índice 0, e 'Total Gross' no índice 1 (baseado no dicionário de dados fornecido)
        actor = data[0]
        total_gross = float(data[1].replace('$', '').replace('M', ''))  # Convertendo a receita para float
        
        # Armazenar o ator e sua receita total bruta na lista
        actors_gross.append((actor, total_gross))
    
    # Ordenar os atores pela receita total bruta de forma decrescente
    sorted_actors = sorted(actors_gross, key=lambda x: -x[1])
    
    return sorted_actors

# Função para carregar e salvar o resultado em um arquivo de texto
def load_data(sorted_actors, output_file):
    with open(output_file, 'w') as file:
        for actor, gross in sorted_actors:
            file.write(f'{actor} - ${gross}M\n')
    print(f"Resultado salvo em {output_file}")

# Caminho do arquivo CSV e do arquivo de saída
file_path = 'actors.csv'
output_file = 'etapa-5.txt'

# Executar o processo ELT
lines = extract_data(file_path)
sorted_actors = transform_data(lines)
load_data(sorted_actors, output_file)
