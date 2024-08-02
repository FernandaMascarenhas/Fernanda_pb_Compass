#!/bin/bash

# Cria o diretório 'vendas'
mkdir /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas

# Copia o arquivo de dados_de_vendas para o diretório 'vendas'
cp /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/ecommerce/dados_de_vendas.csv /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/

# Cria um subdiretório 'backup' dentro de 'vendas'
mkdir /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup

# Obtém a data atual no formato YYYYMMDD e armazena na variável DATA
DATA=$(date +%Y%m%d)

# Copia o dados_de_vendas.csv para o diretório 'backup', adicionando a data ao nome do arquivo
cp /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/dados_de_vendas.csv /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/dados-$DATA.csv

# Renomeia o arquivo para incluir o 'backup-'
mv /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/dados-$DATA.csv /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/backup-dados-$DATA.csv

# Grava a data e hora do sistema no arquivo 'relatorio.txt' no diretório 'backup'
echo "Data do sistema: $(date '+%Y/%m/%d %H:%M')" > /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/relatorio.txt

# Ordena as datas e armazena em DATAS_ORDENADAS
# 'tail -n +2' ignora a primeira linha (cabeçalho), 'cut' extrai a coluna de datas
# 'sort' ordena as datas
DATAS_ORDENADAS=$(tail -n +2 /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/dados_de_vendas.csv | cut -d ',' -f 5 | sort -t '/' -k 3,3 -k 2,2 -k 1,1)

# Obtém a primeira data da lista ordenada
PRIMEIRA_DATA=$(echo "$DATAS_ORDENADAS" | head -n 1)

# Obtém a última data da lista ordenada
ULTIMA_DATA=$(echo "$DATAS_ORDENADAS" | tail -n 1)

# Adiciona a primeira e última data ao relatório
echo "Data do primeiro registro: $PRIMEIRA_DATA" >> /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/relatorio.txt
echo "Data do último registro: $ULTIMA_DATA" >> /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/relatorio.txt

# Conta o número de produtos únicos
# 'cut' extrai a coluna de produtos, 'sort' ordena, 'uniq' remove duplicatas, 'wc -l' conta as linhas
PRODUTOS=$(tail -n +2 /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/dados_de_vendas.csv | cut -d ',' -f 2 | sort | uniq | wc -l)

# Adiciona o total de itens diferentes vendidos ao relatório
echo "Total de itens diferentes vendidos: $PRODUTOS" >> /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/relatorio.txt

# Adiciona as primeiras 10 linhas do arquivo de backup ao relatório
echo "Primeiras 10 linhas do arquivo:" >> /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/relatorio.txt
head -n 10 /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/backup-dados-$DATA.csv >> /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/relatorio.txt

# Compacta o arquivo de backup em um arquivo ZIP
zip /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/backup-dados-$DATA.zip /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/backup-dados-$DATA.csv

# Remove o arquivo CSV de backup após a compactação
rm /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/backup/backup-dados-$DATA.csv

# Remove o arquivo de vendas original do diretório 'vendas'
rm /home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-2/vendas/dados_de_vendas.csv
