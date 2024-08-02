#!/bin/bash

BASE_DIR="/home/fernanda-mascarenhas/Fernanda_pb_Compass/Sprint_1/Desafio/etapa-3"
# Cria o diretório 'vendas'
mkdir $BASE_DIR/vendas

# Copia o arquivo de dados_de_vendas para o diretório 'vendas'
cp $BASE_DIR/ecommerce/dados_de_vendas_1.csv $BASE_DIR/vendas/
ARQUIVO_VENDAS="$BASE_DIR/vendas/dados_de_vendas_1.csv"

# Cria um subdiretório 'backup' dentro de 'vendas'
mkdir $BASE_DIR/vendas/backup

# Obtém a data atual no formato YYYYMMDD e armazena na variável DATA
DATA=$(date +%Y%m%d)

# Copia o dados_de_vendas.csv para o diretório 'backup', adicionando a data ao nome do arquivo
cp $ARQUIVO_VENDAS $BASE_DIR/vendas/backup/dados-$DATA.csv

# Renomeia o arquivo para incluir o 'backup-'
mv $BASE_DIR/vendas/backup/dados-$DATA.csv $BASE_DIR/vendas/backup/backup-dados-$DATA.csv

# Grava a data e hora do sistema no arquivo 'relatorio.txt' no diretório 'backup'
echo "Data do sistema: $(date '+%Y/%m/%d %H:%M')" > $BASE_DIR/vendas/backup/relatorio_1.txt

# Ignora a primeira linha (cabeçalho) e obtém a primeira data e  última data
PRIMEIRA_DATA=$(tail -n +2 "$ARQUIVO_VENDAS" | head -n 1 | cut -d ',' -f 5)
ULTIMA_DATA=$(tail -n +2 "$ARQUIVO_VENDAS" | tail -n 1 | cut -d ',' -f 5)

# Adiciona a primeira e última data ao relatório
echo "Data do primeiro registro: $PRIMEIRA_DATA" >> $BASE_DIR/vendas/backup/relatorio_1.txt
echo "Data do último registro: $ULTIMA_DATA" >> $BASE_DIR/vendas/backup/relatorio_1.txt

# Conta o número de produtos únicos
# 'cut' extrai a coluna de produtos, 'sort' ordena, 'uniq' remove duplicatas, 'wc -l' conta as linhas
PRODUTOS=$(tail -n +2 $ARQUIVO_VENDAS | cut -d ',' -f 2 | sort | uniq | wc -l)

# Adiciona o total de itens diferentes vendidos ao relatório
echo "Total de itens diferentes vendidos: $PRODUTOS" >> $BASE_DIR/vendas/backup/relatorio_1.txt

# Adiciona as primeiras 10 linhas do arquivo de backup ao relatório
echo "Primeiras 10 linhas do arquivo:" >> $BASE_DIR/vendas/backup/relatorio_1.txt
head -n 10 $BASE_DIR/vendas/backup/backup-dados-$DATA.csv >> $BASE_DIR/vendas/backup/relatorio_1.txt

# Compacta o arquivo de backup em um arquivo ZIP
zip $BASE_DIR/vendas/backup/backup-dados-$DATA.zip $BASE_DIR/vendas/backup/backup-dados-$DATA.csv

# Remove o arquivo CSV de backup após a compactação
rm $BASE_DIR/vendas/backup/backup-dados-$DATA.csv

# Remove o arquivo de vendas original do diretório 'vendas'
rm $ARQUIVO_VENDAS
