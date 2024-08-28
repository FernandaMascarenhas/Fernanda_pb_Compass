file_path = 'actors.csv'

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        print("Arquivo aberto com sucesso!")
        # Imprime as primeiras linhas para verificar o conteúdo
        for _ in range(5):  # Ler as primeiras 5 linhas
            print(file.readline().strip())
except FileNotFoundError:
    print(f"O arquivo {file_path} não foi encontrado.")
except PermissionError:
    print(f"Permissão negada para acessar o arquivo {file_path}.")
except Exception as e:
    print(f"Erro ao abrir o arquivo: {e}")
