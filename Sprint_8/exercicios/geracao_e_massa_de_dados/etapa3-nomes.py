# Passo 1: Instalar biblioteca names para geração de nomes aleatórios.

# Passo 2: Importar as bibliotecas random, time, os e names em seu código
import random
import names
import time
import os

# Passo 3: Definir Parâmetros para a Geração de Dados
# Configuração da semente de aleatoriedade
random.seed(40)

# Quantidade de nomes únicos e aleatórios
qtd_nomes_unicos = 3000
qtd_nomes_aleatorios = 10000000

# Passo 4: Gerar Nomes Aleatórios
aux = []

for i in range(0, qtd_nomes_unicos):
    aux.append(names.get_full_name())

print("Gerando {} nomes aleatórios".format(qtd_nomes_aleatorios))

dados = []

for i in range(0, qtd_nomes_aleatorios):
    dados.append(random.choice(aux))

# Passo 5: Salvar os Nomes em um Arquivo de Texto
with open('nomes_aleatorios.txt', 'w') as file:
    file.write('\n'.join(dados))


