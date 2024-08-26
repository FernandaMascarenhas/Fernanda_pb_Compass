import json

# Abrindo e lendo o arquivo JSON
with open('person.json', 'r') as arquivo:
    dados = json.load(arquivo)

# Imprimindo o conteúdo do arquivo JSON
print(dados)
