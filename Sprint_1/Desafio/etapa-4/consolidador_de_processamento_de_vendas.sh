#!/bin/bash

# Caminho do diretório contendo os arquivos de relatório
DIR="./vendas/backup"

# Arquivo final
RELATORIO_FINAL="relatorio_final.txt"

# Concatenando os arquivos de relatório no arquivo de saída
cat "$DIR/relatorio.txt" "$DIR/relatorio_1.txt" "$DIR/relatorio_2.txt" > $RELATORIO_FINAL

echo "Relatório consolidado criado em $RELATORIO_FINAL"