import csv

# Função para processar o arquivo CSV e gerar o relatório
def processar_notas(arquivo_csv):
    with open(arquivo_csv, 'r') as f:
        linhas = f.readlines()

    estudantes = []

    # Processar cada linha do CSV
    for linha in linhas:
        dados = linha.strip().split(',')
        nome = dados[0]
        notas = list(map(int, dados[1:]))

        # Identificar as três maiores notas e calcular a média
        maiores_notas = sorted(notas, reverse=True)[:3]
        media_maiores_notas = round(sum(maiores_notas) / 3, 2)

        # Adicionar o resultado à lista de estudantes
        estudantes.append((nome, maiores_notas, media_maiores_notas))

    # Ordenar os estudantes pelo nome
    estudantes_ordenados = sorted(estudantes, key=lambda x: x[0])

    # Gerar o relatório
    for estudante in estudantes_ordenados:
        nome, maiores_notas, media = estudante
        if media.is_integer():
            print(f"Nome: {nome} Notas: {maiores_notas} Média: {media:.1f}")
        else:
            print(f"Nome: {nome} Notas: {maiores_notas} Média: {media:.2f}")

processar_notas('estudantes.csv')
